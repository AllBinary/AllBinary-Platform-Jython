# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package views.admin.inventory

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class InventoryUploadMediaUtil(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.visual.media.MediaUtil import MediaUtil
        self.logUtil = LogUtil.getInstance()
        self.mediaUtil = MediaUtil.getInstance()
        self.LARGEWIDTH = 1024
        self.LARGEHEIGHT = 1024
        self.MEDIUMWIDTH = 256
        self.MEDIUMHEIGHT = 256
        self.SMALLWIDTH = 128
        self.SMALLHEIGHT = 128
        self.SMALL = "Small"
        self.MEDIUM = "Medium"
        self.LARGE = "Large"
        if "storeFrontInterface" not in vars(self): self.storeFrontInterface = None
        if "itemInterface" not in vars(self): self.itemInterface = None
    

    @java_hints(storeFrontInterface="StoreFrontInterface", itemInterface="ItemInterface")
    def __init__(self, storeFrontInterface, itemInterface):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
        InventoryUploadMediaUtil._init_fields(self)
        self.storeFrontInterface = storeFrontInterface
        self.itemInterface = itemInterface
    

    # throws Exception
    @java_hints(byteArray="list[int]", fileName="str", mediaData="MediaData")
    def saveFiles(self, byteArray, fileName, mediaData):
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.communication.http.file.upload.media.UploadMediaSingleton import UploadMediaSingleton
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileUtil import FileUtil
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.visual.media.MediaData import MediaData
        from ab.org.allbinary.logic.visual.media.MediaTypeData import MediaTypeData
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
            self.logUtil.putF("Start FileName: " + (fileName if fileName is not None else "null"), self, "saveFiles()")
        if StringValidationUtil.getInstance().isEmpty(fileName):
            raise Exception("Image File Name Was Null")
        fileUtil = FileUtil.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(URLGLOBALS.getWebappPath())
        stringBuffer.append(self.storeFrontInterface.getCurrentHostNamePath())
        stringBuffer.append(self.itemInterface.getCategory())
        fullPath = unicode(stringBuffer)
        imageDirectoryFile = AbFile.createAbFile(fullPath)
        if not (java_predicate(imageDirectoryFile, "isDirectory")):
            raise Exception("Unable to save file to non existant directory")
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(fullPath)
        stringBuffer.append(fileName)
        stringBuffer.append(AbPathData.getInstance().EXTENSION_SEP)
        stringBuffer.append(mediaData.getName())
        originalImageFile = AbFile.createAbFile(unicode(stringBuffer))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
            self.logUtil.putF("Saving Original Image: " + java_str(originalImageFile), self, "saveFiles()")
        originalImageFile.createNewFile()
        (getattr(fileUtil, "write_j2_1", fileUtil.write) if type(fileUtil).__name__ == "FileUtil" else fileUtil.write)(ByteArrayInputStream(byteArray), originalImageFile)
        uploadMedia = UploadMediaSingleton.getInstance()
        isMediaSupported = uploadMedia.isWriterSupported(mediaData.getName()) or uploadMedia.isReaderSupported(mediaData.getName())
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append("Is Image Type: ")
            stringBuffer.append(mediaData.getName())
            stringBuffer.append(" supported: ")
            stringBuffer.appendboolean(isMediaSupported)
            self.logUtil.putF(unicode(stringBuffer), self, "saveFiles()")
        defaultMediaData = MediaData.getDefault()
        self.setFileNames(fileName)
        if isMediaSupported:
            isMediaResizable = uploadMedia.isWriterMedia(mediaData.getName(), MediaTypeData.getInstance().RESIZABLE_MEDIA)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
                stringBuffer.delete(0, stringBuffer.length())
                stringBuffer.append("Is ")
                stringBuffer.append(unicode(mediaData))
                stringBuffer.append(" Image Resize Supported:")
                stringBuffer.appendboolean(uploadMedia.isSupported(mediaData.getName()))
                stringBuffer.append(" WriterMedia: ")
                stringBuffer.appendboolean(isMediaResizable)
                self.logUtil.putF(unicode(stringBuffer), self, "saveFiles()")
            if isMediaResizable:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
                    self.logUtil.putF("Saving Small Image: " + (_js if [_js for _js in (self.itemInterface.getSmallImage(),)][0] is not None else "null"), self, "saveFiles()")
                self.mediaUtil.saveImageFile(originalImageFile, self.itemInterface.getSmallImage(), fullPath, mediaData, self.SMALLWIDTH, self.SMALLHEIGHT)
                self.mediaUtil.saveImageFile(originalImageFile, self.itemInterface.getMediumImage(), fullPath, mediaData, self.MEDIUMWIDTH, self.MEDIUMHEIGHT)
                self.mediaUtil.saveImageFile(originalImageFile, self.itemInterface.getLargeImage(), fullPath, mediaData, self.LARGEWIDTH, self.LARGEHEIGHT)
            else:
                isConvertable = mediaData.isConvertableTo(defaultMediaData)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
                    stringBuffer.delete(0, stringBuffer.length())
                    stringBuffer.append("Converting: ")
                    stringBuffer.append(defaultMediaData.getName())
                    stringBuffer.append(" into ")
                    stringBuffer.append(mediaData.getName())
                    stringBuffer.append(" if Convertable is it: ")
                    stringBuffer.appendboolean(isConvertable)
                    self.logUtil.putF(unicode(stringBuffer), self, "saveFiles()")
                if isConvertable:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
                        self.logUtil.putF("Saving Small Image: " + (_js if [_js for _js in (self.itemInterface.getSmallImage(),)][0] is not None else "null"), self, "saveFiles()")
                    self.mediaUtil.saveImageFile(originalImageFile, self.itemInterface.getSmallImage(), fullPath, defaultMediaData, self.SMALLWIDTH, self.SMALLHEIGHT)
                    self.mediaUtil.saveImageFile(originalImageFile, self.itemInterface.getMediumImage(), fullPath, defaultMediaData, self.MEDIUMWIDTH, self.MEDIUMHEIGHT)
                    self.mediaUtil.saveImageFile(originalImageFile, self.itemInterface.getLargeImage(), fullPath, defaultMediaData, self.LARGEWIDTH, self.LARGEHEIGHT)
                else:
                    smallImageFile = AbFile.createAbFile(self.itemInterface.getSmallImage())
                    smallImageFile.createNewFile()
                    (getattr(fileUtil, "write_j2_1", fileUtil.write) if type(fileUtil).__name__ == "FileUtil" else fileUtil.write)(ByteArrayInputStream(byteArray), smallImageFile)
                    mediumImageFile = AbFile.createAbFile(self.itemInterface.getMediumImage())
                    smallImageFile.createNewFile()
                    (getattr(fileUtil, "write_j2_1", fileUtil.write) if type(fileUtil).__name__ == "FileUtil" else fileUtil.write)(ByteArrayInputStream(byteArray), mediumImageFile)
                    largeImageFile = AbFile.createAbFile(self.itemInterface.getSmallImage())
                    largeImageFile.createNewFile()
                    (getattr(fileUtil, "write_j2_1", fileUtil.write) if type(fileUtil).__name__ == "FileUtil" else fileUtil.write)(ByteArrayInputStream(byteArray), largeImageFile)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
            commonStrings = CommonStrings.getInstance()
            self.logUtil.putF(commonStrings.END, self, "saveFiles()")
        return self.itemInterface
    

    @java_hints(fileName="str")
    def setFileNames(self, fileName):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.media.MediaData import MediaData
        stringBuffer = StringMaker()
        stringBuffer.append(self.itemInterface.getId())
        stringBuffer.append(AbPathData.getInstance().EXTENSION_SEP)
        stringBuffer.append(MediaData.getDefault().getName())
        END = unicode(stringBuffer)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(fileName)
        stringBuffer.append(self.SMALL)
        stringBuffer.append(END)
        newImageFileName = unicode(stringBuffer)
        self.itemInterface.setSmallImage(newImageFileName)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(fileName)
        stringBuffer.append(self.MEDIUM)
        stringBuffer.append(END)
        newImageFileName = unicode(stringBuffer)
        self.itemInterface.setMediumImage(newImageFileName)
        stringBuffer.delete(0, stringBuffer.length())
        stringBuffer.append(fileName)
        stringBuffer.append(self.LARGE)
        stringBuffer.append(END)
        newImageFileName = unicode(stringBuffer)
        self.itemInterface.setLargeImage(newImageFileName)
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.http.file.upload.media.UploadMediaSingleton import UploadMediaSingleton
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FileUtil import FileUtil
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.visual.media.MediaData import MediaData
# from org.allbinary.logic.visual.media.MediaTypeData import MediaTypeData
# from org.allbinary.logic.visual.media.MediaUtil import MediaUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


