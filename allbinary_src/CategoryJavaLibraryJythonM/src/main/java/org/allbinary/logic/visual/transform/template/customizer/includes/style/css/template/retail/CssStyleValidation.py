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
# package org.allbinary.logic.visual.transform.template.customizer.includes.style.css.template.retail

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
class CssStyleValidation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Validation, DomNodeInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("cssStyleElementVector", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "cssStyleElementVector" not in vars(self): self.cssStyleElementVector = None

    def __init__(self, *args):
        if len(args) == 0:
            CssStyleValidation._constructor0(self, *args)
        elif len(args) == 1:
            CssStyleValidation.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Document" for base in type(args[0]).__mro__)):
            CssStyleValidation._constructor1_1(self, *args)
        else:
            CssStyleValidation._constructor1_2(self, *args)
    

    def _constructor0(self):
        CssStyleValidation._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        super(CssStyleValidation, self).__init__()
        CssStyleValidation._init_fields(self)
        self.cssStyleElementVector = BasicArrayListD()
    

    @java_hints(document="Document")
    def _constructor1_1(self, document):
        CssStyleValidation._java_defaults(self)
        from ab.org.allbinary.logic.visual.dhtml.style.StylesValidationFactory import StylesValidationFactory
        from ab.org.w3c.dom.Document import Document
        super(CssStyleValidation, self).__init__()
        CssStyleValidation._init_fields(self)
        self.cssStyleElementVector = StylesValidationFactory.getInstance().getInstance(document)
    

    @java_hints(hashMap="HashMap")
    def _constructor1_2(self, hashMap):
        CssStyleValidation._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.visual.dhtml.style.StylesValidationFactory import StylesValidationFactory
        super(CssStyleValidation, self).__init__()
        CssStyleValidation._init_fields(self)
        self.cssStyleElementVector = getattr(StylesValidationFactory, "getInstance_j1_2", StylesValidationFactory.getInstance)(hashMap)
    

    def isValid(self):
        from ab.org.allbinary.logic.control.validate.ValidationInterface import ValidationInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            isValid = True
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.IS_VALID)
            size = self.cssStyleElementVector.size()
            for i in range(0, size):
                styleValidationInterface = self.cssStyleElementVector.get(i)
                if not (java_predicate(styleValidationInterface, "isValid")):
                    isValid = False
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("End: " + java_str(isValid), self, self.commonStrings.IS_VALID)
            return isValid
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
            return unicode(stringBuffer)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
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
        from ab.org.allbinary.logic.visual.dhtml.style.StyleData import StyleData
        from ab.org.allbinary.logic.visual.dhtml.style.StylesData import StylesData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = document.createElement(StylesData.getInstance().NAME)
        styleNode = document.createElement(StyleData.getInstance().NAME)
        node.appendChild(styleNode)
        size = self.cssStyleElementVector.size()
        for i in range(0, size):
            styleDomNodeInterface = self.cssStyleElementVector.get(i)
            styleNode.appendChild(styleDomNodeInterface.toXmlNode(document))
        return node
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.control.validate.ValidationInterface import ValidationInterface
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.visual.dhtml.style.StyleData import StyleData
# from org.allbinary.logic.visual.dhtml.style.StylesData import StylesData
# from org.allbinary.logic.visual.dhtml.style.StylesValidationFactory import StylesValidationFactory
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


