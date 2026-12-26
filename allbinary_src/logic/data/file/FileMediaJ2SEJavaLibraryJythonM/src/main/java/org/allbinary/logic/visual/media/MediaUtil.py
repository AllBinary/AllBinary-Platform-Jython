# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.visual.media

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


#import com.sun.imageio.plugins.common.ImageUtil;
class MediaUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return MediaUtil.instance
    

    def __init__(self):
        MediaUtil._init_fields(self)
    

    # throws Exception
    @java_hints(originalImageFile="AbFile", newImageFileName="str", category="str", mediaData="MediaData", newWidth="int", newHeight="int")
    def saveImageFile(self, originalImageFile, newImageFileName, category, mediaData, newWidth, newHeight):
        from ab.org.allbinary.logic.visual.media.ImageIOUtil import ImageIOUtil
        from ab.org.allbinary.logic.visual.media.ImageIOUtil import ImageIOUtil
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.media.image.ImageUtil import ImageUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        if originalImageFile is None or not (java_predicate(originalImageFile, "isFile")):
            raise Exception("Original Image File Does Not Exist.")
        bufferedImage = ImageIOUtil.read(originalImageFile)
        if bufferedImage is None:
            raise Exception("Unable to find ImageReader for this file.")
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            hashMap = self.getImageBufferPropertyHashMap(bufferedImage)
            self.logUtil.putF("Image Properties: " + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null"), self, "saveImageFile()")
        imageFile = AbFile.createAbFile((category if category is not None else "null") + (newImageFileName if newImageFileName is not None else "null"))
        imageFile.createNewFile()
        imageUtil = ImageUtil.getInstance()
        newBufferedImage = imageUtil.createBufferedImageForSave(bufferedImage, newWidth, newHeight)
        isWritten = ImageIOUtil.write(newBufferedImage, mediaData.getName(), imageFile)
        if not (isWritten):
            raise Exception("Unable to write.")
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            commonLabels = CommonLabels.getInstance()
            stringBuffer = StringMaker()
            stringBuffer.append("Get Path: ")
            stringBuffer.append(originalImageFile.getPath())
            stringBuffer.append("\nNewImageFileName: ")
            stringBuffer.append(newImageFileName)
            stringBuffer.append("\nCategory: ")
            stringBuffer.append(category)
            stringBuffer.append("\nSave File Type: ")
            stringBuffer.append(mediaData.getName())
            stringBuffer.append("\nNew").append(commonLabels.WIDTH_LABEL)
            stringBuffer.appendint(newWidth)
            stringBuffer.append("\nNew").append(commonLabels.HEIGHT_LABEL)
            stringBuffer.appendint(newHeight)
            stringBuffer.append("\nFile Length: ")
            stringBuffer.appendlong(originalImageFile.length())
            stringBuffer.append("\nNew File Length: ")
            stringBuffer.appendlong(imageFile.length())
            self.logUtil.putF(unicode(stringBuffer), self, "saveImageFile()")
    

    @staticmethod
    @java_hints(bufferedImage="BufferedImage")
    def getImageBufferPropertyHashMap(bufferedImage):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        propertyStringArray = bufferedImage.getPropertyNames()
        if propertyStringArray is not None:
            for index in range(0, len(propertyStringArray)):
                propertyObject = bufferedImage.getProperty(propertyStringArray[index])
                hashMap.put(propertyStringArray[index], unicode(propertyObject))
        return hashMap
# from java.awt.image.BufferedImage import BufferedImage
# from java.awt.image.RenderedImage import RenderedImage
# from java.util.HashMap import HashMap
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.image.ImageUtil import ImageUtil
# from org.allbinary.string.CommonLabels import CommonLabels


def _MediaUtil_instance():
    return MediaUtil()

lazy_static(MediaUtil, "instance", _MediaUtil_instance)

