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
# III
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.logic.visual.transform.template.customizer.includes.meta

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
from ab.org.allbinary.logic.control.validate.Validation import Validation


@java_inherited_overloads
class MetaValidation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Validation, DomNodeInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("label", None)
        vars(self).setdefault("name", None)
        vars(self).setdefault("httpEquiv", None)
        vars(self).setdefault("content", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "label" not in vars(self): self.label = None
        if "name" not in vars(self): self.name = None
        if "httpEquiv" not in vars(self): self.httpEquiv = None
        if "content" not in vars(self): self.content = None

    def __init__(self, *args):
        if len(args) == 4:
            MetaValidation._constructor4(self, *args)
        elif len(args) == 1:
            MetaValidation._constructor1(self, *args)
    

    @java_hints(htmlMetaAttributeData="HtmlMetaAttributeData", label="str", attributeValue="str", contentValue="str")
    def _constructor4(self, htmlMetaAttributeData, label, attributeValue, contentValue):
        MetaValidation._java_defaults(self)
        from ab.org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaAttributeData import HtmlMetaAttributeData
        from ab.org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaAttributeDataFactory import HtmlMetaAttributeDataFactory
        super(MetaValidation, self).__init__()
        MetaValidation._init_fields(self)
        self.label = label
        if java_equals(htmlMetaAttributeData, HtmlMetaAttributeDataFactory.getInstance().HTTP_EQUIV):
            self.httpEquiv = attributeValue
        elif java_equals(htmlMetaAttributeData, HtmlMetaAttributeDataFactory.getInstance().NAME):
            self.name = attributeValue
        self.content = contentValue
    

    @java_hints(document="Document")
    def _constructor1(self, document):
        MetaValidation._java_defaults(self)
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.w3c.dom.Document import Document
        super(MetaValidation, self).__init__()
        MetaValidation._init_fields(self)
        raise Exception(CommonStrings.getInstance().NOT_IMPLEMENTED)
    

    def isValid(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            valid = True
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
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaAttributeDataFactory import HtmlMetaAttributeDataFactory
        from ab.org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaData import HtmlMetaData
        hashMap = StdUtil.getInstance().createHashMap()
        htmlMetaAttributeDataFactory = HtmlMetaAttributeDataFactory.getInstance()
        hashMap.put(HtmlMetaData.getInstance().LABEL, self.label)
        hashMap.put(unicode(htmlMetaAttributeDataFactory.NAME), self.name)
        hashMap.put(unicode(htmlMetaAttributeDataFactory.HTTP_EQUIV), self.httpEquiv)
        hashMap.put(unicode(htmlMetaAttributeDataFactory.CONTENT), self.content)
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaData import HtmlMetaData
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = getattr(ModDomHelper, "createNameValueNodes_j3_2", ModDomHelper.createNameValueNodes)(document, HtmlMetaData.getInstance().NAME, self.toHashMap())
        return node
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaAttributeData import HtmlMetaAttributeData
# from org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaAttributeDataFactory import HtmlMetaAttributeDataFactory
# from org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaData import HtmlMetaData
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


