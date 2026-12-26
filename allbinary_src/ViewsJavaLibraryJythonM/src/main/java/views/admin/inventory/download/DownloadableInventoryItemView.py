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
# package views.admin.inventory.download

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.http.request.RequestMapInterface import RequestMapInterface
from ab.views.business.context.modules.storefront.HttpStoreComponentView import HttpStoreComponentView


@java_inherited_overloads
class DownloadableInventoryItemView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(HttpStoreComponentView, RequestMapInterface))
    TYPE_ID = 11
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("basicItemData", None)
        vars(self).setdefault("request", None)
        vars(self).setdefault("id", None)
        vars(self).setdefault("itemInterface", None)
        vars(self).setdefault("downloadableItem", None)
        vars(self).setdefault("requestHashMap", None)

    def _init_fields(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.basicItemData = BasicItemData.getInstance()
        if "request" not in vars(self): self.request = None
        if "id" not in vars(self): self.id = None
        if "itemInterface" not in vars(self): self.itemInterface = None
        if "downloadableItem" not in vars(self): self.downloadableItem = None
        if "requestHashMap" not in vars(self): self.requestHashMap = None

    def __init__(self, *args):
        if len(args) == 1:
            DownloadableInventoryItemView._constructor1(self, *args)
        elif len(args) == 2:
            DownloadableInventoryItemView._constructor2(self, *args)
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def _constructor1(self, transformInfoInterface):
        DownloadableInventoryItemView._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(DownloadableInventoryItemView, self).__init__(transformInfoInterface)
        DownloadableInventoryItemView._init_fields(self)
        self.request = self.getPageContext().getRequest()
        self.getFormData()
    

    @java_hints(transformInfoInterface="TransformInfoInterface", empty="str")
    def _constructor2(self, transformInfoInterface, empty):
        DownloadableInventoryItemView._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(DownloadableInventoryItemView, self).__init__(transformInfoInterface)
        DownloadableInventoryItemView._init_fields(self)
        self.request = self.getPageContext().getRequest()
    

    def getTypeId(self):
        return DownloadableInventoryItemView.TYPE_ID
    

    # throws Exception
    def getFormData(self):
        from ab.org.allbinary.logic.communication.http.request.MultipartRequestParams import MultipartRequestParams
        self.setRequestHashMap(MultipartRequestParams(self.request).toHashMap())
        self.id = self.getRequestHashMap().get(self.basicItemData.ID)
    

    def addDomNodeInterfaces(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemView import BasicItemView
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadableItemView import DownloadableItemView
        vector = BasicArrayListD()
        if self.downloadableItem is not None:
            vector.add(DownloadableItemView(self.downloadableItem))
        self.addDomNodeInterface(BasicItemView(self.itemInterface, vector))
    

    # throws Exception
    def view(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.addDomNodeInterfaces()
            return java_super_call(super(DownloadableInventoryItemView, self), "view")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "view()", e)
            raise e
    

    # throws Exception
    @java_hints(fileItem="FileItem")
    def processFile(self, fileItem):
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileUtil import FileUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        fileName = fileItem.getName()
        fullPath = self.getItemFilePath()
        itemResourceFile = AbFile.createAbFile(fullPath)
        itemResourceFile.mkdir()
        stringBuffer = StringMaker()
        stringBuffer.append(fullPath)
        stringBuffer.append(fileName)
        self.logUtil.putF("FileName: " + (fileName if fileName is not None else "null"), self, "processFile()")
        file = AbFile.createAbFile(unicode(stringBuffer))
        self.logUtil.putF(file.getPath(), self, "processFiles()")
        file.createNewFile()
        byteArray = fileItem.get()
        FileUtil.getInstance().write(ByteArrayInputStream(byteArray), file)
    

    # throws Exception
    @java_hints(fileItem="FileItem")
    def unzip(self, fileItem):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.zip.ZipFileUtil import ZipFileUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        fileName = fileItem.getName()
        fullPath = self.getItemFilePath()
        stringBuffer = StringMaker()
        stringBuffer.append(fullPath)
        stringBuffer.append(fileName)
        self.logUtil.putF("FileName: " + (fileName if fileName is not None else "null"), self, "unzip()")
        file = AbFile.createAbFile(unicode(stringBuffer))
        self.logUtil.putF(file.getPath(), self, "unzip()")
        ZipFileUtil.getInstance().unzip(fullPath, file, fileName)
    

    def getItemFilePath(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.file.FilePathData import FilePathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        storeFrontInterface = StoreFrontFactory.getInstance(self.getWeblisketSession().getStoreName())
        filePathData = FilePathData.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(URLGLOBALS.getWebappPath())
        stringBuffer.append(storeFrontInterface.getCurrentHostNamePath())
        stringBuffer.append(self.itemInterface.getCategory())
        stringBuffer.appendchar(filePathData.SEPARATORCHAR)
        stringBuffer.append(self.itemInterface.getId())
        stringBuffer.appendchar(filePathData.SEPARATORCHAR)
        stringBuffer.append(self.downloadableItem.getId())
        stringBuffer.appendchar(filePathData.SEPARATORCHAR)
        return unicode(stringBuffer)
    

    @java_hints(requestHashMap="HashMap")
    def setRequestHashMap(self, requestHashMap):
        from ab.java.util.HashMap import HashMap
        self.requestHashMap = requestHashMap
    

    def getRequestHashMap(self):
        from ab.java.util.HashMap import HashMap
        return self.requestHashMap
    

    def getDownloadableItem(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadableItem import DownloadableItem
        return self.downloadableItem
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.business.user.commerce.inventory.item.BasicItemView import BasicItemView
# from org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
# from org.allbinary.business.user.commerce.inventory.item.download.DownloadableItem import DownloadableItem
# from org.allbinary.business.user.commerce.inventory.item.download.DownloadableItemView import DownloadableItemView
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.http.request.MultipartRequestParams import MultipartRequestParams
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FilePathData import FilePathData
# from org.allbinary.logic.io.file.FileUtil import FileUtil
# from org.allbinary.logic.io.file.zip.ZipFileUtil import ZipFileUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.apache.commons.fileupload.FileItem import FileItem
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


