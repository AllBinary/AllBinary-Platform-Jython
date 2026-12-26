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
# package org.allbinary.logic.visual.transform.template.customizer.hedges.heading

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
from ab.org.allbinary.logic.control.validate.Validation import Validation


@java_inherited_overloads
class HeadingValidation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Validation, DomNodeInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("title", None)
        vars(self).setdefault("logo", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "title" not in vars(self): self.title = None
        if "logo" not in vars(self): self.logo = None

    def __init__(self, *args):
        if len(args) == 0:
            HeadingValidation._constructor0(self, *args)
        elif len(args) == 1:
            HeadingValidation.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Document" for base in type(args[0]).__mro__)):
            HeadingValidation._constructor1_1(self, *args)
        else:
            HeadingValidation._constructor1_2(self, *args)
    

    def _constructor0(self):
        HeadingValidation._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoValidation import LogoValidation
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.title.TitleValidation import TitleValidation
        super(HeadingValidation, self).__init__()
        HeadingValidation._init_fields(self)
        self.title = TitleValidation()
        self.logo = LogoValidation()
    

    @java_hints(document="Document")
    def _constructor1_1(self, document):
        HeadingValidation._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.template.customizer.hedges.heading.HeadingData import HeadingData
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoData import LogoData
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoValidation import LogoValidation
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.title.TitleData import TitleData
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.title.TitleValidation import TitleValidation
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        super(HeadingValidation, self).__init__()
        HeadingValidation._init_fields(self)
        headingNodeList = document.getElementsByTagName(HeadingData.NAME)
        titleNode = DomSearchHelper.getNode(TitleData.getInstance().NAME, headingNodeList.item(0).getChildNodes())
        logoNode = DomSearchHelper.getNode(LogoData.getInstance().NAME, headingNodeList.item(0).getChildNodes())
        self.title = TitleValidation(titleNode)
        self.logo = LogoValidation(logoNode)
    

    @java_hints(hashMap="HashMap")
    def _constructor1_2(self, hashMap):
        HeadingValidation._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        super(HeadingValidation, self).__init__()
        HeadingValidation._init_fields(self)
        self.getFormData(hashMap)
    

    # throws Exception
    @java_hints(hashMap="HashMap")
    def getFormData(self, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoValidation import LogoValidation
        from ab.org.allbinary.logic.visual.transform.template.customizer.widgets.title.TitleValidation import TitleValidation
        self.title = TitleValidation(hashMap)
        self.logo = LogoValidation(hashMap)
    

    def isValid(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            valid = True
            titleValid = True
            logoValid = True
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.IS_VALID)
            if not (java_predicate(self.title, "isValid")):
                titleValid = False
            if not (java_predicate(self.logo, "isValid")):
                logoValid = False
            else:
                self.logo.processLogoFile()
            if not (titleValid) and not (logoValid):
                valid = False
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("HeadingValidation: " + java_str(valid), self, self.commonStrings.IS_VALID)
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
            valid = True
            titleValid = True
            logoValid = True
            stringBuffer = StringMaker()
            if not (java_predicate(self.title, "isValid")):
                titleValid = False
            if not (java_predicate(self.logo, "isValid")):
                logoValid = False
            if not (titleValid) and not (logoValid):
                valid = False
            if not (valid):
                stringBuffer.append("Include a title and/or logo for the header.")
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
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.visual.transform.template.customizer.hedges.heading.HeadingData import HeadingData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(HeadingData.NAME)
        node.appendChild(self.logo.toXmlNode(document))
        node.appendChild(self.title.toXmlNode(document))
        return node
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoData import LogoData
# from org.allbinary.logic.visual.transform.template.customizer.widgets.logo.LogoValidation import LogoValidation
# from org.allbinary.logic.visual.transform.template.customizer.widgets.title.TitleData import TitleData
# from org.allbinary.logic.visual.transform.template.customizer.widgets.title.TitleValidation import TitleValidation
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


