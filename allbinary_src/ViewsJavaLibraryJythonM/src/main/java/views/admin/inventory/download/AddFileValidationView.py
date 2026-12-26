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
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.control.validate.ValidationComponentInterface import ValidationComponentInterface
from ab.views.admin.inventory.download.DownloadableInventoryItemView import DownloadableInventoryItemView


@java_inherited_overloads
class AddFileValidationView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(DownloadableInventoryItemView, ValidationComponentInterface))
    ADDPRODUCT = "Finish"
    ADDANOTHERDOWNLOADABLE = "Add Another"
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
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItemValidation import BasicItemValidation
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadableItem import DownloadableItem
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadableItemValidation import DownloadableItemValidation
        from ab.org.allbinary.business.user.commerce.money.MoneyException import MoneyException
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.InventoryEntity import InventoryEntity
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
            command = self.getRequestHashMap().get(GLOBALS2.ADMINCOMMAND)
            if StringValidationUtil.getInstance().isEmpty(command) or (java_compare_to(command, AddFileValidationView.ADDPRODUCT) != 0 and java_compare_to(command, AddFileValidationView.ADDANOTHERDOWNLOADABLE) != 0):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("Invalid AdminCommand=" + (command if command is not None else "null"), self, self.commonStrings.IS_VALID)
                return False
            try:
                inventoryEntity = InventoryEntityFactory.getInstance().getInventoryEntityInstance()
                self.itemInterface = inventoryEntity.getItem(self.id)
            except MoneyException as e:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.put("Existing Item With MoneyException", self, self.commonStrings.IS_VALID, e)
            if self.itemInterface is None:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("Item Does Not Exist", self, self.commonStrings.IS_VALID)
                return False
            if java_predicate(BasicItemValidation(self.itemInterface), "isValid") == False:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("BasicItem is not valid", self, self.commonStrings.IS_VALID)
                return False
            storeFrontInterface = StoreFrontFactory.getInstance(self.getWeblisketSession().getStoreName())
            fullCategory = unicode(StringMaker().append(URLGLOBALS.getWebappPath()).append(storeFrontInterface.getCurrentHostNamePath()).append(self.itemInterface.getCategory()))
            categoryFile = AbFile.createAbFile(fullCategory)
            if not (java_predicate(categoryFile, "isDirectory")):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("Category Does Not Exist: " + (fullCategory if fullCategory is not None else "null"), self, self.commonStrings.IS_VALID)
                return False
            downloadableFileObject = self.getRequestHashMap().get(DownloadItemData.FILE)
            if HttpFileUploadUtil.getInstance().isValid(downloadableFileObject):
                fileItem = downloadableFileObject
                fileName = fileItem.getName()
                size = fileItem.getSize()
                getattr(HttpFileUploadUtil, "log_j1_2", HttpFileUploadUtil.log)(fileItem)
                if self.isValid(fileName, size) == False:
                    return False
                else:
                    self.processFile(fileItem)
                    self.getRequestHashMap().put(DownloadItemData.SIZE, unicode(size))
            else:
                self.getRequestHashMap().remove(DownloadItemData.FILE)
            licenseFileObject = self.getRequestHashMap().get(DownloadItemData.LICENSE_FILE)
            if HttpFileUploadUtil.getInstance().isValid(licenseFileObject):
                fileItem = licenseFileObject
                fileName = fileItem.getName()
                size = fileItem.getSize()
                getattr(HttpFileUploadUtil, "log_j1_2", HttpFileUploadUtil.log)(fileItem)
                if self.isValid(fileName, size) == False:
                    pass
                else:
                    self.processFile(fileItem)
            else:
                self.getRequestHashMap().remove(DownloadItemData.LICENSE_FILE)
            extraFilesObject = self.getRequestHashMap().get(DownloadItemData.EXTRA_FILES)
            if HttpFileUploadUtil.getInstance().isValid(extraFilesObject):
                fileItem = extraFilesObject
                fileName = fileItem.getName()
                size = fileItem.getSize()
                getattr(HttpFileUploadUtil, "log_j1_2", HttpFileUploadUtil.log)(fileItem)
                if self.isValid(fileName, size) == False:
                    pass
                else:
                    self.processFile(fileItem)
                    self.unzip(fileItem)
            else:
                self.getRequestHashMap().remove(DownloadItemData.EXTRA_FILES)
            hashMap = self.getRequestHashMap()
            hashMap.put(self.basicItemData.ID, self.itemInterface.getId())
            licenseObject = hashMap.get(DownloadItemData.LICENSE_FILE)
            if licenseObject is not None:
                hashMap.put(DownloadItemData.LICENSE_FILE, (licenseObject).getName())
            else:
                hashMap.put(DownloadItemData.LICENSE_FILE, StringUtil.getInstance().EMPTY_STRING)
            fileObject = hashMap.get(DownloadItemData.FILE)
            if fileObject is not None:
                hashMap.put(DownloadItemData.FILE, (fileObject).getName())
            else:
                hashMap.put(DownloadItemData.FILE, StringUtil.getInstance().EMPTY_STRING)
            self.downloadableItem = DownloadableItem(hashMap)
            downloadableItemValidation = DownloadableItemValidation(self.downloadableItem)
            if java_predicate(downloadableItemValidation, "isValid") == False:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("DownloadableItem is not valid", self, self.commonStrings.IS_VALID)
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
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadableItemValidation import DownloadableItemValidation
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
            if StringValidationUtil.getInstance().isEmpty(command) or (java_compare_to(command, AddFileValidationView.ADDPRODUCT) != 0 and java_compare_to(command, AddFileValidationView.ADDANOTHERDOWNLOADABLE) != 0):
                return StringUtil.getInstance().EMPTY_STRING
            if self.itemInterface is None:
                ITEM_NOT_FOUND = "Item Does Not Exist"
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF(ITEM_NOT_FOUND, self, "validationInfo()")
                return ITEM_NOT_FOUND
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
                stringBuffer.append(" does not exist.")
                stringBuffer.append("<br />")
            downloadableFileObject = self.getRequestHashMap().get(DownloadItemData.FILE)
            if HttpFileUploadUtil.getInstance().isValid(downloadableFileObject):
                fileItem = downloadableFileObject
                fileName = fileItem.getName()
                size = fileItem.getSize()
                self.validationInfo(stringBuffer, fileName, size)
            else:
                stringBuffer.append("Download File Missing")
                stringBuffer.append("<br/>")
            licenseFileObject = self.getRequestHashMap().get(DownloadItemData.LICENSE_FILE)
            if HttpFileUploadUtil.getInstance().isValid(licenseFileObject):
                fileItem = licenseFileObject
                fileName = fileItem.getName()
                size = fileItem.getSize()
                self.validationInfo(stringBuffer, fileName, size)
            else:
                pass
            extraFilesObject = self.getRequestHashMap().get(DownloadItemData.EXTRA_FILES)
            if HttpFileUploadUtil.getInstance().isValid(extraFilesObject):
                fileItem = extraFilesObject
                fileName = fileItem.getName()
                size = fileItem.getSize()
                self.validationInfo(stringBuffer, fileName, size)
            else:
                pass
            if self.downloadableItem is not None:
                downloadableItemValidation = DownloadableItemValidation(self.downloadableItem)
                if java_predicate(downloadableItemValidation, "isValid") == False:
                    log = downloadableItemValidation.validationInfo()
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                        self.logUtil.putF(log, self, self.commonStrings.IS_VALID)
                    stringBuffer.append(log)
                    stringBuffer.append("<br/>")
            return unicode(stringBuffer)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Failed to generate validation error info", self, "validationInfo()", e)
            return "Error Getting Validation Info"
    

    # throws Exception
    @java_hints(fileName="str", size="long")
    def isValid_j2(self, fileName, size):
        from ab.org.allbinary.logic.io.file.FileData import FileData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        fileData = FileData.getInstance()
        if size > fileData.MINDOWNLOADABLEFILESIZE:
            if size < fileData.MAXDOWNLOADABLEFILESIZE:
                if not (StringValidationUtil.getInstance().isValidRequired(fileName, fileData.MINLEN, fileData.MAXLEN)):
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                        stringBuffer = StringMaker()
                        stringBuffer.append("File name is not valid: ")
                        stringBuffer.append(fileName)
                        self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.IS_VALID)
                    return False
                else:
                    pass
            else:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    stringBuffer = StringMaker()
                    stringBuffer.append("File Size To Large: ")
                    stringBuffer.appendlong(size)
                    stringBuffer.append(">")
                    stringBuffer.appendint(fileData.MAXDOWNLOADABLEFILESIZE)
                    self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.IS_VALID)
                return False
        else:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                stringBuffer = StringMaker()
                stringBuffer.append("File Size To Small: ")
                stringBuffer.appendlong(size)
                stringBuffer.append(">")
                stringBuffer.appendint(fileData.MINDOWNLOADABLEFILESIZE)
                self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.IS_VALID)
            return False
        return True

    def isValid(self, *args):
        implementation = AddFileValidationView.__dict__.get("isValid_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AddFileValidationView)(*args)
        return super(AddFileValidationView, self).isValid(*args)
    

    @java_hints(stringBuffer="StringMaker", fileName="str", size="long")
    def validationInfo_j3(self, stringBuffer, fileName, size):
        from ab.org.allbinary.logic.io.file.FileData import FileData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        fileData = FileData.getInstance()
        if size > fileData.MINDOWNLOADABLEFILESIZE:
            if size < fileData.MAXDOWNLOADABLEFILESIZE:
                if not (StringValidationUtil.getInstance().isValidRequired(fileName, fileData.MINLEN, fileData.MAXLEN)):
                    stringBuffer.append("File Name must be more than ")
                    stringBuffer.appendint(fileData.MINLEN)
                    stringBuffer.append(" and less than ")
                    stringBuffer.appendint(fileData.MAXLEN)
                    stringBuffer.append(" characters in length: ")
                    stringBuffer.append(fileName)
                    stringBuffer.append("<br/>")
                else:
                    pass
            else:
                stringBuffer.append("File Is Not The Right Size. ")
                stringBuffer.appendint(fileData.MINDOWNLOADABLEFILESIZE)
                stringBuffer.append("< >")
                stringBuffer.appendint(fileData.MAXDOWNLOADABLEFILESIZE)
                stringBuffer.append("<br/>")

    def validationInfo(self, *args):
        implementation = AddFileValidationView.__dict__.get("validationInfo_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AddFileValidationView)(*args)
        return super(AddFileValidationView, self).validationInfo(*args)
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return java_super_call(super(AddFileValidationView, self), "getTransformInfoInterface")
# from java.util.HashMap import HashMap
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.user.commerce.inventory.item.BasicItemData import BasicItemData
# from org.allbinary.business.user.commerce.inventory.item.BasicItemValidation import BasicItemValidation
# from org.allbinary.business.user.commerce.inventory.item.download.DownloadItemData import DownloadItemData
# from org.allbinary.business.user.commerce.inventory.item.download.DownloadableItem import DownloadableItem
# from org.allbinary.business.user.commerce.inventory.item.download.DownloadableItemValidation import DownloadableItemValidation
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
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.apache.commons.fileupload.FileItem import FileItem
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


