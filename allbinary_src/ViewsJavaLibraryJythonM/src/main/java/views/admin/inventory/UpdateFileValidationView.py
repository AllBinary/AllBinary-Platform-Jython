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
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.control.validate.ValidationComponentInterface import ValidationComponentInterface
from ab.views.admin.inventory.InventoryItemView import InventoryItemView


@java_inherited_overloads
class UpdateFileValidationView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(InventoryItemView, ValidationComponentInterface))
    UPDATEPRODUCT = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        UpdateFileValidationView._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(UpdateFileValidationView, self).__init__(transformInfoInterface)
        UpdateFileValidationView._init_fields(self)
    

    def isValid_j0(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemValidation import BasicItemValidation
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.communication.http.file.upload.HttpFileUploadUtil import HttpFileUploadUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            command = self.getRequestHashMap().get(GLOBALS2.ADMINCOMMAND)
            if command is None or java_compare_to(command, UpdateFileValidationView.UPDATEPRODUCT) != 0:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("Invalid AdminCommand=" + (command if command is not None else "null"), self, self.commonStrings.IS_VALID)
                return False
            if java_predicate(BasicItemValidation(self.itemInterface), "isValid") == False:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("BasicItem is not valid", self, self.commonStrings.IS_VALID)
                return False
            storeFrontInterface = StoreFrontFactory.getInstance(self.getWeblisketSession().getStoreName())
            stringBuffer = StringMaker()
            stringBuffer.append(URLGLOBALS.getWebappPath())
            stringBuffer.append(storeFrontInterface.getCurrentHostNamePath())
            stringBuffer.append(self.itemInterface.getCategory())
            fullCategory = unicode(stringBuffer)
            categoryFile = AbFile.createAbFile(fullCategory)
            if not (java_predicate(categoryFile, "isDirectory")):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("Category Does Not Exist: " + (fullCategory if fullCategory is not None else "null"), self, self.commonStrings.IS_VALID)
                return False
            inventoryEntity = InventoryEntityFactory.getInstance().getInventoryEntityInstance()
            if inventoryEntity.getItem(self.itemInterface.getId()) is None:
                return False
            anyType = self.getRequestHashMap().get(self.basicItemData.IMAGE)
            if HttpFileUploadUtil.getInstance().isValid(anyType):
                fileItem = anyType
                size = fileItem.getSize()
                fileName = fileItem.getName()
                getattr(HttpFileUploadUtil, "log_j1_2", HttpFileUploadUtil.log)(fileItem)
                if self.isValid(fileName, size) == False:
                    return False
            return True
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.put("Exception in validation", self, self.commonStrings.IS_VALID, e)
            return False
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    # throws Exception
    def validationInfo_j0(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemValidation import BasicItemValidation
        from ab.org.allbinary.business.user.commerce.money.MoneyException import MoneyException
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.communication.http.file.upload.HttpFileUploadUtil import HttpFileUploadUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        stringBuffer = StringMaker()
        command = self.getRequestHashMap().get(GLOBALS2.ADMINCOMMAND)
        if command is None or java_compare_to(command, UpdateFileValidationView.UPDATEPRODUCT) != 0:
            return CommonSeps.getInstance().SPACE
        stringBuffer.append(BasicItemValidation(self.itemInterface).validationInfo())
        storeFrontInterface = StoreFrontFactory.getInstance(self.getWeblisketSession().getStoreName())
        fullCategory = (_js if [_js for _js in (URLGLOBALS.getWebappPath(),)][0] is not None else "null") + (_js if [_js for _js in (storeFrontInterface.getCurrentHostNamePath(),)][0] is not None else "null") + (_js if [_js for _js in (self.itemInterface.getCategory(),)][0] is not None else "null")
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Category: " + (fullCategory if fullCategory is not None else "null"), self, "validationInfo()")
        try:
            if InventoryEntityFactory.getInstance().getInventoryEntityInstance().getItem(self.itemInterface.getId()) is None:
                stringBuffer.append("Item does not exist.<br>")
        except MoneyException as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Existing Item With MoneyException", self, "validationInfo()")
        anyType = self.getRequestHashMap().get(self.basicItemData.IMAGE)
        if HttpFileUploadUtil.getInstance().isValid(anyType):
            fileItem = anyType
            size = fileItem.getSize()
            fileName = fileItem.getName()
            fileItemFieldName = fileItem.getFieldName()
            self.validationInfo(stringBuffer, fileName, fileItemFieldName, size)
        return unicode(stringBuffer)
    

    # throws Exception
    @java_hints(fileName="str", size="long")
    def isValid_j2(self, fileName, size):
        from ab.org.allbinary.logic.io.file.FileData import FileData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        fileData = FileData.getInstance()
        if size > fileData.MINIMAGEFILESIZE:
            if size < fileData.MAXIMAGEFILESIZE:
                if not (StringValidationUtil.getInstance().isValidRequired(fileName, fileData.MINLEN, fileData.MAXLEN)):
                    return False
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    stringBuffer = StringMaker()
                    stringBuffer.append("File Size To Large: ")
                    stringBuffer.appendlong(size)
                    stringBuffer.append(">")
                    stringBuffer.appendint(fileData.MAXIMAGEFILESIZE)
                    self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.IS_VALID)
                return False
            self.processImageFiles()
        return True

    def isValid(self, *args):
        implementation = UpdateFileValidationView.__dict__.get("isValid_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, UpdateFileValidationView)(*args)
        return super(UpdateFileValidationView, self).isValid(*args)
    

    @java_hints(stringBuffer="StringMaker", fileName="str", fileItemFieldName="str", size="long")
    def validationInfo_j4(self, stringBuffer, fileName, fileItemFieldName, size):
        from ab.org.allbinary.logic.io.file.FileData import FileData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        fileData = FileData.getInstance()
        if size > fileData.MINIMAGEFILESIZE:
            if java_compare_to(fileItemFieldName, self.basicItemData.IMAGE) == 0:
                if size < fileData.MAXIMAGEFILESIZE:
                    if not (StringValidationUtil.getInstance().isValidRequired(fileName, fileData.MINLEN, fileData.MAXLEN)):
                        stringBuffer.append("FileName must be >")
                        stringBuffer.appendint(fileData.MINLEN)
                        stringBuffer.append("and <")
                        stringBuffer.appendint(fileData.MAXLEN)
                        stringBuffer.append("<br />")
                else:
                    stringBuffer.append("Image File Is Not The Right Size. ")
                    stringBuffer.appendint(fileData.MINIMAGEFILESIZE)
                    stringBuffer.append("< > ")
                    stringBuffer.appendint(fileData.MAXIMAGEFILESIZE)
                    stringBuffer.append("<br />")

    def validationInfo(self, *args):
        implementation = UpdateFileValidationView.__dict__.get("validationInfo_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, UpdateFileValidationView)(*args)
        return super(UpdateFileValidationView, self).validationInfo(*args)
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return java_super_call(super(UpdateFileValidationView, self), "getTransformInfoInterface")
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.business.user.commerce.inventory.item.BasicItemValidation import BasicItemValidation
# from org.allbinary.business.user.commerce.money.MoneyException import MoneyException
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.http.file.upload.HttpFileUploadUtil import HttpFileUploadUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FileData import FileData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.apache.commons.fileupload.FileItem import FileItem
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _UpdateFileValidationView_UPDATEPRODUCT():
    from ab.org.allbinary.string.CommonStrings import CommonStrings
    return CommonStrings.getInstance().UPDATE

lazy_static(UpdateFileValidationView, "UPDATEPRODUCT", _UpdateFileValidationView_UPDATEPRODUCT)

