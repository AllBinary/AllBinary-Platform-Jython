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
# package org.allbinary.logic.visual.transform.template.customizer.widgets.logo

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
from ab.org.allbinary.logic.control.validate.Validation import Validation


@java_inherited_overloads
class LogoValidation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Validation, DomNodeInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("logoFileItem", None)
        vars(self).setdefault("logoAbPath", None)
        vars(self).setdefault("logoFile", None)
        vars(self).setdefault("isFile", False)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "logoFileItem" not in vars(self): self.logoFileItem = None
        if "logoAbPath" not in vars(self): self.logoAbPath = None
        if "logoFile" not in vars(self): self.logoFile = None
        if "isFile" not in vars(self): self.isFile = False

    def __init__(self, *args):
        if len(args) == 0:
            LogoValidation._constructor0(self, *args)
        elif len(args) == 1:
            LogoValidation.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Node" for base in type(args[0]).__mro__)):
            LogoValidation._constructor1_1(self, *args)
        else:
            LogoValidation._constructor1_2(self, *args)
    

    def _constructor0(self):
        LogoValidation._java_defaults(self)
        super(LogoValidation, self).__init__()
        LogoValidation._init_fields(self)
        self.isFile = False
        self.logoAbPath = None
        self.logoFile = None
    

    @java_hints(node="Node")
    def _constructor1_1(self, node):
        LogoValidation._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoData import LogoData
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoData import LogoData
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.w3c.dom.Node import Node
        super(LogoValidation, self).__init__()
        LogoValidation._init_fields(self)
        self.isFile = False
        self.logoAbPath = AbPath(DomSearchHelper.getNode(LogoData.getInstance().IMAGEPATH, node.getChildNodes()).getNodeValue(), StringUtil.getInstance().EMPTY_STRING)
        self.logoFile = DomSearchHelper.getNode(LogoData.getInstance().IMAGEFILENAME, node.getChildNodes()).getNodeValue()
    

    @java_hints(hashMap="HashMap")
    def _constructor1_2(self, hashMap):
        LogoValidation._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        super(LogoValidation, self).__init__()
        LogoValidation._init_fields(self)
        self.isFile = True
        self.getFormData(hashMap)
    

    # throws Exception
    @java_hints(hashMap="HashMap")
    def getFormData(self, hashMap):
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoData import LogoData
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoData import LogoData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.communication.http.request.HttpRequestUtil import HttpRequestUtil
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.apache.commons.fileupload.FileItem import FileItem
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        self.logoFileItem = hashMap.get(LogoData.getInstance().IMAGE)
        self.logoAbPath = AbPath(hashMap.get(LogoData.getInstance().IMAGEPATH), StringUtil.getInstance().EMPTY_STRING)
        if self.logoFileItem is not None:
            self.logoFile = HttpRequestUtil.getInstance().generateFileName(self.logoFileItem.getName())
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            stringBuffer = StringMaker()
            stringBuffer.append("HashMap: ")
            stringBuffer.append(unicode(hashMap))
            stringBuffer.append("\nLogoFileName: ")
            stringBuffer.append(self.logoFile)
            self.logUtil.putF(unicode(stringBuffer), self, "getFormData()")
    

    def isValid(self):
        from ab.org.allbinary.logic.io.file.FileData import FileData
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            valid = True
            fileData = FileData.getInstance()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("LogoValidation", self, self.commonStrings.IS_VALID)
            if not (StringValidationUtil.getInstance().isValidRequired(unicode(self.logoAbPath), 0, 512)):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("logoPath is invalid: " + (_js if [_js for _js in (unicode(self.logoAbPath),)][0] is not None else "null"), self, self.commonStrings.IS_VALID)
                return False
            if not (StringValidationUtil.getInstance().isValidRequired(self.logoFile, fileData.MINLEN, fileData.MAXLEN)):
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("logoFile is invalid: " + (self.logoFile if self.logoFile is not None else "null"), self, self.commonStrings.IS_VALID)
                return False
            if self.isFile:
                if self.logoFileItem is None:
                    return False
                if self.logoFileItem.getSize() > fileData.MAXIMAGEFILESIZE or self.logoFileItem.getSize() < fileData.MINIMAGEFILESIZE:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                        self.logUtil.putF("Image File Is Not The Right Size. " + unicode(fileData.MINIMAGEFILESIZE) + "< > " + unicode(fileData.MAXIMAGEFILESIZE), self, self.commonStrings.IS_VALID)
                    return False
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Logo Validation: " + java_str(valid), self, self.commonStrings.IS_VALID)
            return valid
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put("Failed to validate form", self, self.commonStrings.IS_VALID, e)
            return False
    

    def validationInfo(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringBuffer = StringMaker()
            stringBuffer.append("Logo is not valid.")
            return unicode(stringBuffer)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put("Failed to generate validation error info", self, "validationInfo()", e)
            return "Error Validating Form"
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    def toHashMap(self):
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoData import LogoData
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoData import LogoData
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoData import LogoData
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoData import LogoData
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoData import LogoData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringUtil = StringUtil.getInstance()
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(LogoData.getInstance().IMAGE, stringUtil.EMPTY_STRING)
        if self.logoFile is not None:
            hashMap.put(LogoData.getInstance().IMAGEPATH, unicode(self.logoAbPath))
            hashMap.put(LogoData.getInstance().IMAGEFILENAME, self.logoFile)
        else:
            hashMap.put(LogoData.getInstance().IMAGEPATH, None)
            hashMap.put(LogoData.getInstance().IMAGEFILENAME, self.logoFile)
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoData import LogoData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        hashMap = self.toHashMap()
        return getattr(ModDomHelper, "createNameValueNodes_j3_2", ModDomHelper.createNameValueNodes)(document, LogoData.getInstance().NAME, hashMap)
    

    # throws Exception
    def processLogoFile(self):
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoImageFileUtil import LogoImageFileUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            stringBuffer = StringMaker()
            stringBuffer.append("Processing logoFile: ")
            stringBuffer.append(unicode(self.logoAbPath))
            stringBuffer.append(self.logoFile)
            self.logUtil.putF(unicode(stringBuffer), self, "processLogoFile()")
        LogoImageFileUtil(self.logoAbPath, self.logoFile).saveFiles(self.logoFileItem)
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.http.request.HttpRequestUtil import HttpRequestUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.FileData import FileData
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.apache.commons.fileupload.FileItem import FileItem
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


