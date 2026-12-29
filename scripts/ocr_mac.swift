// Lê a imagem de cada página de um PDF ou de uma foto com o leitor de texto do próprio Mac.
// Uso: swift ocr_mac.swift entrada.(pdf|jpg|png) saida.txt [rapido] [--sem-cortar] [--de N] [--ate M]
// O modo preciso às vezes não carrega. Aí o script passa sozinho para o rápido, que erra mais.
import AppKit
import Foundation
import ImageIO
import PDFKit
import Vision

func sair(_ aviso: String) -> Never {
  FileHandle.standardError.write((aviso + "\n").data(using: .utf8)!)
  exit(1)
}

let a = CommandLine.arguments
guard a.count >= 3 else { sair("Uso: swift ocr_mac.swift entrada.(pdf|jpg|png) saida.txt [rapido] [--sem-cortar] [--de N] [--ate M]") }

var rapido = false
var semCortar = false
var dePag: Int? = nil
var atePag: Int? = nil
var idx = 3
while idx < a.count {
  let arg = a[idx]
  if arg == "rapido" { rapido = true }
  else if arg == "--sem-cortar" { semCortar = true }
  else if arg == "--de", idx + 1 < a.count { dePag = Int(a[idx + 1]); idx += 1 }
  else if arg == "--ate", idx + 1 < a.count { atePag = Int(a[idx + 1]); idx += 1 }
  idx += 1
}

var falhas = 0, erro = ""

func ler(_ foto: CGImage) throws -> String {
  let pedido = VNRecognizeTextRequest()
  pedido.recognitionLevel = rapido ? .fast : .accurate
  pedido.recognitionLanguages = ["pt-BR"]
  pedido.usesLanguageCorrection = false  // não "corrige" grafia antiga
  try VNImageRequestHandler(cgImage: foto, options: [:]).perform([pedido])
  return (pedido.results ?? []).compactMap { $0.topCandidates(1).first?.string }.joined(separator: "\n") + "\n"
}

func lerImagem(_ cg: CGImage) -> String {
  var texto = ""
  let w = cg.width, h = cg.height
  // livro aberto: metade esquerda, depois metade direita (salvo com --sem-cortar)
  let partes = (!semCortar && w > h)
    ? [CGRect(x: 0, y: 0, width: w / 2, height: h), CGRect(x: w / 2, y: 0, width: w - w / 2, height: h)]
    : [CGRect(x: 0, y: 0, width: w, height: h)]
  for parte in partes {
    guard let c = cg.cropping(to: parte) else { continue }
    do {
      do { texto += try ler(c) } catch {
        if rapido { throw error }
        rapido = true
        FileHandle.standardError.write("O modo preciso falhou. Lendo no modo rápido, que erra mais\n".data(using: .utf8)!)
        texto += try ler(c)
      }
    } catch {
      falhas += 1
      erro = error.localizedDescription
    }
  }
  return texto
}

let entradaURL = URL(fileURLWithPath: a[1])
var paginas: [String] = []

if entradaURL.pathExtension.lowercased() == "pdf" {
  guard let livro = PDFDocument(url: entradaURL) else { sair("O Mac não conseguiu abrir este PDF") }
  let inicio = max(0, (dePag ?? 1) - 1)
  let fim = min(livro.pageCount, atePag ?? livro.pageCount)
  if inicio < fim {
    for i in inicio..<fim {
      autoreleasepool {
        var texto = ""
        defer { paginas.append(texto) }
        guard let p = livro.page(at: i) else { falhas += 1; return }
        let b = p.bounds(for: .mediaBox), largura: CGFloat = 3000
        let foto = p.thumbnail(of: NSSize(width: largura, height: largura * b.height / b.width), for: .mediaBox)
        var r = NSRect(origin: .zero, size: foto.size)
        guard let cg = foto.cgImage(forProposedRect: &r, context: nil, hints: nil) else { falhas += 1; return }
        texto = lerImagem(cg)
      }
    }
  }
} else {
  // VNImageRequestHandler(url:) aplica a orientação EXIF da foto automaticamente.
  func lerArquivo(_ url: URL) throws -> String {
    let pedido = VNRecognizeTextRequest()
    pedido.recognitionLevel = rapido ? .fast : .accurate
    pedido.recognitionLanguages = ["pt-BR"]
    pedido.usesLanguageCorrection = false
    try VNImageRequestHandler(url: url, options: [:]).perform([pedido])
    return (pedido.results ?? []).compactMap { $0.topCandidates(1).first?.string }.joined(separator: "\n") + "\n"
  }
  do {
    do { paginas.append(try lerArquivo(entradaURL)) } catch {
      if rapido { throw error }
      rapido = true
      FileHandle.standardError.write("O modo preciso falhou. Lendo no modo rápido, que erra mais\n".data(using: .utf8)!)
      paginas.append(try lerArquivo(entradaURL))
    }
  } catch {
    sair("O Mac não conseguiu abrir esta imagem: \(error.localizedDescription)")
  }
}

if falhas > 0 { FileHandle.standardError.write("\(falhas) partes não foram lidas. \(erro)\n".data(using: .utf8)!) }
if falhas > 0 && paginas.allSatisfy({ $0.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty }) {
  sair("O leitor do Mac não funcionou. Nada foi gravado")
}
do { try paginas.joined(separator: "\n\u{0C}\n").write(toFile: a[2], atomically: true, encoding: .utf8) }
catch { sair("Não deu para gravar: \(error.localizedDescription)") }
