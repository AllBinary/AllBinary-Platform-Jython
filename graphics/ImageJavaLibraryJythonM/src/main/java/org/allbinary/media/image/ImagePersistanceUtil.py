# -*- coding: utf-8 -*-
# 
# To change this license header, choose License Headers in Project Properties. 
# To change this template file, choose Tools | Templates 
# and open the template in the editor.  
# Generated Code Do Not Modify
# package org.allbinary.media.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImagePersistanceUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()

    def __init__(self):
        ImagePersistanceUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ImagePersistanceUtil.instance
    

    # throws Exception
    @java_hints(file="AbFile", bufferedImage="BufferedImage")
    def saveWithBatik(self, file, bufferedImage):
        from ab.org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.apache.batik.ext.awt.image.codec.png.PNGImageWriter import PNGImageWriter
        batikPNGImageWriter = PNGImageWriter()
        fileOutputStream = AbFileOutputStream.createFromAbFile(file)
        try:
            batikPNGImageWriter.writeImage(bufferedImage, fileOutputStream)
        finally:
            fileOutputStream.flush()
            StreamUtil.getInstance().close(fileOutputStream)
        self.logUtil.putF("Wrote Image: " + (_js if [_js for _js in (file.getAbsolutePath(),)][0] is not None else "null"), self, self.commonStrings.SAVE)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(filePath="str", bufferedImage="BufferedImage")
    def saveWithImageIO_j2_1(self, filePath, bufferedImage):
        from ab.java.io.File import File
        (getattr(self, "saveWithImageIO_j2_2", self.saveWithImageIO) if type(self).__name__ == "ImagePersistanceUtil" else self.saveWithImageIO)(File(filePath), bufferedImage)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(file="File", bufferedImage="BufferedImage")
    def saveWithImageIO_j2_2(self, file, bufferedImage):
        from ab.java.io.File import File
        from ab.java.util.Iterator import Iterator
        writer = None
        ios = None
        try:
            iter = ImageIO.getImageWritersByFormatName("jpeg")
            if not (java_predicate(iter, "hasNext")):
                self.logUtil.putF("Unable to save image to jpeg file type.", self, self.commonStrings.SAVE)
                return
            writer = iter.next()
            ios = ImageIO.createImageOutputStream(file)
            writer.setOutput(ios)
            iwp = writer.getDefaultWriteParam()
            iwp.setCompressionMode(ImageWriteParam.MODE_EXPLICIT)
            iwp.setCompressionQuality(0.95)
            writer.write(None, IIOImage(bufferedImage, None, None), iwp)
            self.logUtil.putF("Wrote Image: " + (_js if [_js for _js in (file.getAbsolutePath(),)][0] is not None else "null"), self, self.commonStrings.SAVE)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.SAVE, e)
        finally:
            try:
                if ios is not None:
                    ios.flush()
                    try:
                        if ios is not None:
                            self.logUtil.putF(unicode(ios), ios, self.commonStrings.CLOSE)
                            ios.close()
                    except Exception as e:
                        self.logUtil.put(self.commonStrings.EXCEPTION, ios, self.commonStrings.CLOSE, e)
                if writer is not None:
                    writer.dispose()
            except OSError as e2:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.SAVE, e2)

    def saveWithImageIO(self, *args):
        if len(args) == 2 and True and (args[0] is None or isinstance(args[0], basestring)) and (args[1] is None or any(base.__name__ == "BufferedImage" for base in type(args[1]).__mro__)):
            return ImagePersistanceUtil.__dict__["saveWithImageIO_j2_1"].__get__(self, ImagePersistanceUtil)(*args)
        if len(args) == 2:
            return ImagePersistanceUtil.__dict__["saveWithImageIO_j2_2"].__get__(self, ImagePersistanceUtil)(*args)
        implementation = ImagePersistanceUtil.__dict__.get("saveWithImageIO_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ImagePersistanceUtil)(*args)
        return super(ImagePersistanceUtil, self).saveWithImageIO(*args)
# from java.awt.image.BufferedImage import BufferedImage
# from java.io.File import File
# from java.io.IOException import IOException
# from java.util.Iterator import Iterator
# from javax.imageio.IIOImage import IIOImage
# from javax.imageio.ImageIO import ImageIO
# from javax.imageio.ImageWriteParam import ImageWriteParam
# from javax.imageio.ImageWriter import ImageWriter
# from javax.imageio.stream.ImageOutputStream import ImageOutputStream
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.apache.batik.ext.awt.image.codec.png.PNGImageWriter import PNGImageWriter


def _ImagePersistanceUtil_instance():
    return ImagePersistanceUtil()

lazy_static(ImagePersistanceUtil, "instance", _ImagePersistanceUtil_instance)

