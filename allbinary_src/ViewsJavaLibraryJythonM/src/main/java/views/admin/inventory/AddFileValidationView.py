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
class AddFileValidationView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(InventoryItemView, ValidationComponentInterface))
    ADDPRODUCT = "Add Product"
    NEXTSTEP = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("basicItemData", None)

    def _init_fields(self):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.basicItemData = BasicItemData.getInstance()
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        AddFileValidationView._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(AddFileValidationView, self).__init__(transformInfoInterface)
        AddFileValidationView._init_fields(self)
    

    def isValid_j0(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemValidation import BasicItemValidation
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.communication.http.file.upload.HttpFileUploadUtil import HttpFileUploadUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            command = self.getRequestHashMap().get(GLOBALS2.ADMINCOMMAND)
            if StringValidationUtil.getInstance().isEmpty(command) or (java_compare_to(command, AddFileValidationView.ADDPRODUCT) != 0 and java_compare_to(command, AddFileValidationView.NEXTSTEP) != 0):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    stringBuffer = StringMaker()
                    stringBuffer.append("Invalid AdminCommand: ")
                    stringBuffer.append(command)
                    stringBuffer.append(" must be: ")
                    stringBuffer.append(AddFileValidationView.ADDPRODUCT)
                    stringBuffer.append(" or ")
                    stringBuffer.append(AddFileValidationView.NEXTSTEP)
                    self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.IS_VALID)
                return False
            basicItemValidation = BasicItemValidation(self.itemInterface)
            if java_predicate(basicItemValidation, "isValid") == False:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF(basicItemValidation.validationInfo(), self, self.commonStrings.IS_VALID)
                return False
            storeFrontInterface = StoreFrontFactory.getInstance(self.getWeblisketSession().getStoreName())
            self.itemInterface.setCategory((_js if [_js for _js in (storeFrontInterface.getCategoryPath(),)][0] is not None else "null") + (_js if [_js for _js in (self.itemInterface.getCategory(),)][0] is not None else "null"))
            fullCategory = unicode(StringMaker().append(URLGLOBALS.getWebappPath()).append(storeFrontInterface.getCurrentHostNamePath()).append(self.itemInterface.getCategory()))
            categoryFile = AbFile.createAbFile(fullCategory)
            if not (java_predicate(categoryFile, "isDirectory")):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("Category Does Not Exist: " + (fullCategory if fullCategory is not None else "null"), self, self.commonStrings.IS_VALID)
                return False
            if InventoryEntityFactory.getInstance().getInventoryEntityInstance().getItem(self.itemInterface.getId()) is not None:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("Item Already Exists", self, self.commonStrings.IS_VALID)
                return False
            imageFileItemObject = self.getRequestHashMap().get(self.basicItemData.IMAGE)
            if HttpFileUploadUtil.getInstance().isValid(imageFileItemObject):
                fileItem = imageFileItemObject
                fileName = fileItem.getName()
                size = fileItem.getSize()
                getattr(HttpFileUploadUtil, "log_j1_2", HttpFileUploadUtil.log)(fileItem)
                if self.isValid(fileName, size) == False:
                    return False
            return True
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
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
    

    def validationInfo_j0(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemValidation import BasicItemValidation
        from ab.org.allbinary.business.user.commerce.money.MoneyException import MoneyException
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.communication.http.file.upload.HttpFileUploadUtil import HttpFileUploadUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringBuffer = StringMaker()
            command = self.getRequestHashMap().get(GLOBALS2.ADMINCOMMAND)
            if StringValidationUtil.getInstance().isEmpty(command) or (java_compare_to(command, AddFileValidationView.ADDPRODUCT) != 0 and java_compare_to(command, AddFileValidationView.NEXTSTEP) != 0):
                return StringUtil.getInstance().EMPTY_STRING
            basicItemValidation = BasicItemValidation(self.itemInterface)
            if java_predicate(basicItemValidation, "isValid") == False:
                stringBuffer.append(basicItemValidation.validationInfo())
                stringBuffer.append("<br/>")
            storeFrontInterface = StoreFrontFactory.getInstance(self.getWeblisketSession().getStoreName())
            fullCategory = unicode(StringMaker().append(URLGLOBALS.getWebappPath()).append(storeFrontInterface.getCurrentHostNamePath()).append(self.itemInterface.getCategory()))
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Category: " + (fullCategory if fullCategory is not None else "null"), self, "validationInfo()")
            categoryFile = AbFile.createAbFile(fullCategory)
            if not (java_predicate(categoryFile, "isDirectory")):
                stringBuffer.append("Category ")
                stringBuffer.append(self.itemInterface.getCategory())
                stringBuffer.append(" does not exist.<br />")
            try:
                if InventoryEntityFactory.getInstance().getInventoryEntityInstance().getItem(self.itemInterface.getId()) is not None:
                    stringBuffer.append("Id is already in use. Refresh the page for a valid id.<br/>")
            except MoneyException as e:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("Existing Item With MoneyException", self, "validationInfo()")
            anyType = self.getRequestHashMap().get(self.basicItemData.IMAGE)
            if HttpFileUploadUtil.getInstance().isValid(anyType):
                fileItem = anyType
                fileName = fileItem.getName()
                fileItemFieldName = fileItem.getFieldName()
                size = fileItem.getSize()
                self.validationInfo(stringBuffer, fileName, fileItemFieldName, size)
            return unicode(stringBuffer)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Failed to generate validation error info", self, "validationInfo()", e)
            return "Error Getting Validation Info"
    

    # throws Exception
    @java_hints(fileName="str", size="long")
    def isValid_j2(self, fileName, size):
        from ab.org.allbinary.logic.communication.http.file.upload.media.UploadMediaSingleton import UploadMediaSingleton
        from ab.org.allbinary.logic.io.file.FileData import FileData
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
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
                    pathData = AbPathData.getInstance()
                    extension = pathData.getExtension(fileName)
                    uploadMedia = UploadMediaSingleton.getInstance()
                    if not (uploadMedia.isWriterSupported(extension)) and not (uploadMedia.isReaderSupported(extension)):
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
        else:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                stringBuffer = StringMaker()
                stringBuffer.append("File Size To Small: ")
                stringBuffer.appendlong(size)
                stringBuffer.append(">")
                stringBuffer.appendint(fileData.MINIMAGEFILESIZE)
                self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.IS_VALID)
            return False
        return True

    def isValid(self, *args):
        implementation = AddFileValidationView.__dict__.get("isValid_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AddFileValidationView)(*args)
        return super(AddFileValidationView, self).isValid(*args)
    

    @java_hints(stringBuffer="StringMaker", fileName="str", fileItemFieldName="str", size="long")
    def validationInfo_j4(self, stringBuffer, fileName, fileItemFieldName, size):
        from ab.org.allbinary.logic.communication.http.file.upload.media.UploadMediaSingleton import UploadMediaSingleton
        from ab.org.allbinary.logic.io.file.FileData import FileData
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        fileData = FileData.getInstance()
        if size > fileData.MINIMAGEFILESIZE:
            if java_compare_to(fileItemFieldName, self.basicItemData.IMAGE) == 0:
                if size < fileData.MAXIMAGEFILESIZE:
                    if not (StringValidationUtil.getInstance().isValidRequired(fileName, fileData.MINLEN, fileData.MAXLEN)):
                        stringBuffer.append("FileName must be >")
                        stringBuffer.appendint(fileData.MINLEN)
                        stringBuffer.append(" and <")
                        stringBuffer.appendint(fileData.MAXLEN)
                        stringBuffer.append("<br/>")
                    else:
                        pathData = AbPathData.getInstance()
                        extension = pathData.getExtension(fileName)
                        uploadMedia = UploadMediaSingleton.getInstance()
                        if not (uploadMedia.isWriterSupported(extension)) and not (uploadMedia.isReaderSupported(extension)):
                            stringBuffer.append("Image type: ")
                            stringBuffer.append(extension)
                            stringBuffer.append(" not supported.<br />")
                else:
                    stringBuffer.append("Image File Is To Large. ")
                    stringBuffer.appendint(fileData.MINIMAGEFILESIZE)
                    stringBuffer.append(" < > ")
                    stringBuffer.appendint(fileData.MAXIMAGEFILESIZE)
                    stringBuffer.append("<br/>")
        else:
            stringBuffer.append("Image File Is To Small. ")
            stringBuffer.appendint(fileData.MINIMAGEFILESIZE)
            stringBuffer.append(" < > ")
            stringBuffer.appendint(fileData.MAXIMAGEFILESIZE)
            stringBuffer.append("<br/>")

    def validationInfo(self, *args):
        implementation = AddFileValidationView.__dict__.get("validationInfo_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AddFileValidationView)(*args)
        return super(AddFileValidationView, self).validationInfo(*args)
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return java_super_call(super(AddFileValidationView, self), "getTransformInfoInterface")
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.business.user.commerce.inventory.item.BasicItemValidation import BasicItemValidation
# from org.allbinary.business.user.commerce.money.MoneyException import MoneyException
# from org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntityFactory import InventoryEntityFactory
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.communication.http.file.upload.HttpFileUploadUtil import HttpFileUploadUtil
# from org.allbinary.logic.communication.http.file.upload.media.UploadMediaSingleton import UploadMediaSingleton
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FileData import FileData
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.apache.commons.fileupload.FileItem import FileItem
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _AddFileValidationView_NEXTSTEP():
    from ab.org.allbinary.string.CommonLabels import CommonLabels
    return java_str(CommonLabels.getInstance().NEXT) + " Step"

lazy_static(AddFileValidationView, "NEXTSTEP", _AddFileValidationView_NEXTSTEP)

