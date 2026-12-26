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
from ab.org.allbinary.logic.control.validate.ValidationComponentInterface import ValidationComponentInterface
from ab.views.admin.inventory.download.DownloadableInventoryItemView import DownloadableInventoryItemView


@java_inherited_overloads
class DeleteFileValidationView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(DownloadableInventoryItemView, ValidationComponentInterface))
    def _java_defaults(self):
        vars(self).setdefault("downloadItemId", None)

    def _init_fields(self):
        if "downloadItemId" not in vars(self): self.downloadItemId = None
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        DeleteFileValidationView._java_defaults(self)
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(DeleteFileValidationView, self).__init__(transformInfoInterface, StringUtil.getInstance().EMPTY_STRING)
        DeleteFileValidationView._init_fields(self)
        self.getFormData()
    

    # throws Exception
    def getFormData(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.logic.communication.http.request.RequestParams import RequestParams
        hashMap = RequestParams(self.request).toHashMap()
        if hashMap is None:
            raise Exception("No Request Params Found")
        self.id = hashMap.get(self.basicItemData.ID)
        self.downloadItemId = hashMap.get(DownloadItemData.ID)
    

    def isValid(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.downloads.DownloadItemsEntity import DownloadItemsEntity
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.downloads.DownloadItemsEntityFactory import DownloadItemsEntityFactory
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        try:
            if self.id is None or not (StringValidationUtil.getInstance().isNumber(self.id)):
                return False
            inventoryEntity = InventoryEntityFactory.getInstance().getInventoryEntityInstance()
            self.itemInterface = inventoryEntity.getItem(self.id)
            if self.itemInterface is None:
                return False
            downloadItemsEntity = DownloadItemsEntityFactory.getInstance().getDownloadItemsEntityInstance()
            vector = downloadItemsEntity.getForItem(self.id, self.downloadItemId)
            if vector.size() != 1:
                return False
            return True
        except Exception as e:
            return False
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    def validationInfo(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.downloads.DownloadItemsEntity import DownloadItemsEntity
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.downloads.DownloadItemsEntityFactory import DownloadItemsEntityFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        try:
            stringBuffer = StringMaker()
            if self.id is None or not (StringValidationUtil.getInstance().isNumber(self.id)):
                stringBuffer.append("Id is not valid.<br />")
            if InventoryEntityFactory.getInstance().getInventoryEntityInstance().getItem(self.id) is None:
                stringBuffer.append("Item does not exist.<br />")
            downloadItemsEntity = DownloadItemsEntityFactory.getInstance().getDownloadItemsEntityInstance()
            vector = downloadItemsEntity.getForItem(self.id, self.downloadItemId)
            if vector.size() == 0:
                stringBuffer.append("DownloadItem does not exist.<br />")
            if vector.size() > 1:
                stringBuffer.append("To Many DownloadItems exist.<br />")
            return unicode(stringBuffer)
        except Exception as e:
            return "Unkown Validation Error.<br />"
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return java_super_call(super(DeleteFileValidationView, self), "getTransformInfoInterface")
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
# from org.allbinary.data.tables.user.commerce.inventory.item.downloads.DownloadItemsEntity import DownloadItemsEntity
# from org.allbinary.data.tables.user.commerce.inventory.item.downloads.DownloadItemsEntityFactory import DownloadItemsEntityFactory
# from org.allbinary.logic.communication.http.request.RequestParams import RequestParams
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


