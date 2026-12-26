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
# package org.allbinary.logic.visual.dhtml.style.css.property

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class CssProperty(DomNodeInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "propertyName" not in vars(self): self.propertyName = None
        if "cssPropertyValues" not in vars(self): self.cssPropertyValues = None

    def __init__(self, *args):
        if len(args) == 1:
            CssProperty.__jconstructor1(self, *args)

    def __jconstructor1(self, *args):
        if True and (args[0] is None or isinstance(args[0], basestring)):
            CssProperty._constructor1_1(self, *args)
        else:
            CssProperty._constructor1_2(self, *args)
    

    @java_hints(name="str")
    def _constructor1_1(self, name):
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssPropertyValues import CssPropertyValues
        CssProperty._init_fields(self)
        self.propertyName = name
        self.cssPropertyValues = CssPropertyValues()
    

    @java_hints(node="Node")
    def _constructor1_2(self, node):
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssPropertyData import CssPropertyData
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssPropertyValues import CssPropertyValues
        from ab.org.allbinary.data.tree.dom.DomData import DomData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        CssProperty._init_fields(self)
        propertyNode = DomSearchHelper.getNode(DomData.VALUE, node.getChildNodes())
        self.propertyName = DomNodeHelper.getTextNodeValue(propertyNode)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().STYLE):
            self.logUtil.putF("Name: " + (_js if [_js for _js in (self.getName(),)][0] is not None else "null"), self, "CssProperty()")
        propertyValuesNode = DomSearchHelper.getNode(CssPropertyData.getInstance().VALUES, node.getChildNodes())
        self.cssPropertyValues = CssPropertyValues(propertyValuesNode)
    

    def getName(self):
        return self.propertyName
    

    def toHashMap(self):
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssPropertyData import CssPropertyData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(CssPropertyData.getInstance().NAME, self.propertyName)
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssPropertyData import CssPropertyData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        hashMap = self.toHashMap()
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("CssView HashMap: " + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null"), self, "toXmlNode()")
        node = getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, CssPropertyData.getInstance().NAME, self.propertyName)
        node.appendChild(self.cssPropertyValues.toXmlNode(document))
        return node
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.DomData import DomData
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


