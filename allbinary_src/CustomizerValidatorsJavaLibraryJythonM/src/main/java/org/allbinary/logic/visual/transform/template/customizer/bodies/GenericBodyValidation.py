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
# package org.allbinary.logic.visual.transform.template.customizer.bodies

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
from ab.org.allbinary.logic.control.validate.Validation import Validation


@java_inherited_overloads
class GenericBodyValidation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Validation, DomNodeInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("body", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "body" not in vars(self): self.body = None

    def __init__(self, *args):
        if len(args) == 0:
            GenericBodyValidation._constructor0(self, *args)
        elif len(args) == 1:
            GenericBodyValidation.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or any(base.__name__ == "Document" for base in type(args[0]).__mro__)):
            GenericBodyValidation._constructor1_1(self, *args)
        else:
            GenericBodyValidation._constructor1_2(self, *args)
    

    def _constructor0(self):
        GenericBodyValidation._java_defaults(self)
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        super(GenericBodyValidation, self).__init__()
        GenericBodyValidation._init_fields(self)
        self.body = StringUtil.getInstance().EMPTY_STRING
    

    @java_hints(document="Document")
    def _constructor1_1(self, document):
        GenericBodyValidation._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.template.customizer.bodies.BodyData import BodyData
        from ab.org.allbinary.data.tree.dom.DomData import DomData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        super(GenericBodyValidation, self).__init__()
        GenericBodyValidation._init_fields(self)
        nodeList = document.getElementsByTagName(BodyData.getInstance().NAME)
        for index in range(0, nodeList.getLength()):
            aBodyNode = nodeList.item(index)
            aBodyValueNode = DomSearchHelper.getNode(DomData.VALUE, aBodyNode.getChildNodes())
            self.body = DomNodeHelper.getTextNodeValue(aBodyValueNode)
    

    @java_hints(hashMap="HashMap")
    def _constructor1_2(self, hashMap):
        GenericBodyValidation._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        super(GenericBodyValidation, self).__init__()
        GenericBodyValidation._init_fields(self)
        self.getFormData(hashMap)
    

    # throws Exception
    @java_hints(hashMap="HashMap")
    def getFormData(self, hashMap):
        from ab.org.allbinary.logic.visual.transform.template.customizer.bodies.BodyData import BodyData
        from ab.java.util.HashMap import HashMap
        self.body = hashMap.get(BodyData.getInstance().NAME)
    

    def isValid(self):
        from ab.org.allbinary.logic.visual.transform.template.customizer.bodies.BodyData import BodyData
        from ab.org.allbinary.logic.communication.sql.AbSqlData import AbSqlData
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            isValid = True
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.IS_VALID)
            if not (StringValidationUtil.getInstance().isValidNotRequired(self.body, BodyData.getInstance().MIN, AbSqlData.MAXBLOB)):
                isValid = False
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("BodyValidation: " + java_str(isValid), self, self.commonStrings.IS_VALID)
            return isValid
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put("Failed to validate form", self, self.commonStrings.IS_VALID, e)
            return False
    

    def validationInfo(self):
        from ab.org.allbinary.logic.visual.transform.template.customizer.bodies.BodyData import BodyData
        from ab.org.allbinary.logic.communication.sql.AbSqlData import AbSqlData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            stringBuffer = StringMaker()
            if True:
                stringBuffer.append("Error: Data submitted is < ")
                stringBuffer.appendint(BodyData.getInstance().MIN)
                stringBuffer.append(" or > ")
                stringBuffer.appendint(AbSqlData.MAXBLOB)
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
        from ab.org.allbinary.logic.visual.transform.template.customizer.bodies.BodyData import BodyData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, BodyData.getInstance().NAME, self.body)
        return node
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.DomData import DomData
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.sql.AbSqlData import AbSqlData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


