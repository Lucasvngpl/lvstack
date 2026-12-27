import Vision; import CoreImage; import Foundation; import AppKit
let a=CommandLine.arguments; let ctx=CIContext(); let r=VNGeneratePersonSegmentationRequest()
r.qualityLevel = .accurate; r.outputPixelFormat=kCVPixelFormatType_OneComponent8
let h=VNSequenceRequestHandler(); let t0=Date(); var n=0
for f in try! FileManager.default.contentsOfDirectory(atPath:a[1]).sorted() where f.hasSuffix(".png") {
 let img=CIImage(contentsOf:URL(fileURLWithPath:a[1]+"/"+f))!
 try! h.perform([r],on:img); var m=CIImage(cvPixelBuffer:r.results!.first!.pixelBuffer)
 m=m.transformed(by:CGAffineTransform(scaleX:img.extent.width/m.extent.width,y:img.extent.height/m.extent.height))
 try! ctx.writePNGRepresentation(of:m,to:URL(fileURLWithPath:a[2]+"/"+f),format:.L8,colorSpace:CGColorSpaceCreateDeviceGray()); n+=1 }
print("frames \(n) in \(Date().timeIntervalSince(t0))s")
