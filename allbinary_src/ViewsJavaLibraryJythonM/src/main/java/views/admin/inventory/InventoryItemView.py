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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.communication.http.request.RequestMapInterface import RequestMapInterface
from ab.views.business.context.modules.storefront.HttpStoreComponentView import HttpStoreComponentView


@java_inherited_overloads
class InventoryItemView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(HttpStoreComponentView, RequestMapInterface))
    TYPE_ID = 10
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("basicItemData", None)
        vars(self).setdefault("request", None)
        vars(self).setdefault("imageFileName", None)
        vars(self).setdefault("mediaData", None)
        vars(self).setdefault("itemInterface", None)
        vars(self).setdefault("downloadableItemVector", None)
        vars(self).setdefault("requestHashMap", None)

    def _init_fields(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.basicItemData = BasicItemData.getInstance()
        if "request" not in vars(self): self.request = None
        if "imageFileName" not in vars(self): self.imageFileName = None
        if "mediaData" not in vars(self): self.mediaData = None
        if "itemInterface" not in vars(self): self.itemInterface = None
        if "downloadableItemVector" not in vars(self): self.downloadableItemVector = None
        if "requestHashMap" not in vars(self): self.requestHashMap = None

    def __init__(self, *args):
        if len(args) == 1:
            InventoryItemView._constructor1(self, *args)
        elif len(args) == 2:
            InventoryItemView._constructor2(self, *args)
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def _constructor1(self, transformInfoInterface):
        InventoryItemView._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(InventoryItemView, self).__init__(transformInfoInterface)
        InventoryItemView._init_fields(self)
        self.request = self.getPageContext().getRequest()
        self.getFormData()
    

    @java_hints(transformInfoInterface="TransformInfoInterface", empty="str")
    def _constructor2(self, transformInfoInterface, empty):
        InventoryItemView._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(InventoryItemView, self).__init__(transformInfoInterface)
        InventoryItemView._init_fields(self)
        self.request = self.getPageContext().getRequest()
    

    def getTypeId(self):
        return InventoryItemView.TYPE_ID
    

    # throws Exception
    def getFormData(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItem import BasicItem
        from ab.org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
        from ab.org.allbinary.logic.communication.http.file.upload.HttpFileUploadUtil import HttpFileUploadUtil
        from ab.org.allbinary.logic.communication.http.request.HttpRequestUtil import HttpRequestUtil
        from ab.org.allbinary.logic.communication.http.request.MultipartRequestParams import MultipartRequestParams
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.io.path.PathUtil import PathUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.media.MediaData import MediaData
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        self.setRequestHashMap(MultipartRequestParams(self.request).toHashMap())
        imageFileItemObject = self.getRequestHashMap().get(self.basicItemData.IMAGE)
        if HttpFileUploadUtil.getInstance().isValid(imageFileItemObject):
            fileItem = imageFileItemObject
            if fileItem is not None and fileItem.getSize() > 1:
                self.imageFileName = HttpRequestUtil.getInstance().generateFileName(fileItem.getName())
                pathData = AbPathData.getInstance()
                pathUtil = PathUtil.getInstance()
                self.mediaData = MediaData.get(pathData.getExtension(self.imageFileName))
                self.imageFileName = pathUtil.getWithoutExtension(self.imageFileName)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                    stringBuffer = StringMaker()
                    stringBuffer.append("Uploaded File Data: ")
                    stringBuffer.append(self.imageFileName)
                    stringBuffer.append(" Extension: ")
                    stringBuffer.append(self.mediaData.getName())
                    self.logUtil.putF(unicode(stringBuffer), self, "getFormData()")
        self.itemInterface = BasicItem(self.getRequestHashMap())
    

    def addDomNodeInterfaces(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemView import BasicItemView
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadableItem import DownloadableItem
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadableItemView import DownloadableItemView
        vector = BasicArrayListD()
        downloadableItem = None
        size = self.downloadableItemVector.size()
        for index in range(0, size):
            downloadableItem = self.downloadableItemVector.get(index)
            vector.add(DownloadableItemView(downloadableItem))
        self.addDomNodeInterface(BasicItemView(self.itemInterface, vector))
    

    def getItemInterface(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
        return self.itemInterface
    

    # throws Exception
    def view(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.addDomNodeInterfaces()
            return java_super_call(super(InventoryItemView, self), "view")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "view()", e)
            raise e
    

    # throws Exception
    def processImageFiles(self):
        from ab.views.admin.inventory.InventoryUploadMediaUtil import InventoryUploadMediaUtil
        from ab.java.util.Set import Set
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        set = self.getRequestHashMap().keySet()
        fieldNameArray = set.toArray()
        size = len(fieldNameArray)
        for index in range(0, size):
            fieldName = fieldNameArray[index]
            if java_compare_to(fieldName, self.basicItemData.IMAGE) == 0:
                storeFrontInterface = StoreFrontFactory.getInstance(self.getWeblisketSession().getStoreName())
                inventoryUploadMediaUtil = InventoryUploadMediaUtil(storeFrontInterface, self.itemInterface)
                fileItem = self.getRequestHashMap().get(self.basicItemData.IMAGE)
                self.itemInterface = inventoryUploadMediaUtil.saveFiles(fileItem.get(), self.imageFileName, self.mediaData)
    

    @java_hints(requestHashMap="HashMap")
    def setRequestHashMap(self, requestHashMap):
        from ab.java.util.HashMap import HashMap
        self.requestHashMap = requestHashMap
    

    def getRequestHashMap(self):
        from ab.java.util.HashMap import HashMap
        return self.requestHashMap
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.inventory.item.BasicItem import BasicItem
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.business.user.commerce.inventory.item.BasicItemView import BasicItemView
# from org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
# from org.allbinary.business.user.commerce.inventory.item.download.DownloadableItem import DownloadableItem
# from org.allbinary.business.user.commerce.inventory.item.download.DownloadableItemView import DownloadableItemView
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.http.file.upload.HttpFileUploadUtil import HttpFileUploadUtil
# from org.allbinary.logic.communication.http.request.HttpRequestUtil import HttpRequestUtil
# from org.allbinary.logic.communication.http.request.MultipartRequestParams import MultipartRequestParams
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.io.path.PathUtil import PathUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.visual.media.MediaData import MediaData
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.apache.commons.fileupload.FileItem import FileItem
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


