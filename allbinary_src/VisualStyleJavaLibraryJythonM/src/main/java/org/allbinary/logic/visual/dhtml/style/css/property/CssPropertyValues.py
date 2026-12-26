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


class CssPropertyValues(DomNodeInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "propertyValueVector" not in vars(self): self.propertyValueVector = None

    def __init__(self, *args):
        if len(args) == 0:
            CssPropertyValues._constructor0(self, *args)
        elif len(args) == 1:
            CssPropertyValues._constructor1(self, *args)
    

    def _constructor0(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        CssPropertyValues._init_fields(self)
        self.propertyValueVector = BasicArrayListD()
    

    @java_hints(node="Node")
    def _constructor1(self, node):
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssPropertyValueData import CssPropertyValueData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.data.tree.dom.DomData import DomData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        CssPropertyValues._init_fields(self)
        indexPropertyValueHashMap = StdUtil.getInstance().createHashMap()
        self.propertyValueVector = BasicArrayListD()
        cssPropertyNodeVector = DomSearchHelper.getAllNodes(CssPropertyValueData.getInstance().NAME, node.getChildNodes())
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().STYLE):
            self.logUtil.putF("Number Of Properties: " + unicode(cssPropertyNodeVector.size()), self, "CssProperties()")
        size = cssPropertyNodeVector.size()
        for index in range(0, size):
            cssPropertyValueNode = cssPropertyNodeVector.get(index)
            valueNode = DomSearchHelper.getNode(DomData.VALUE, cssPropertyValueNode.getChildNodes())
            propertyValue = DomNodeHelper.getTextNodeValue(valueNode)
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().STYLE):
                self.logUtil.putF("Property Value: " + (propertyValue if propertyValue is not None else "null"), self, "CssProperties()")
            indexNode = DomSearchHelper.getNode(DomData.INDEX, cssPropertyValueNode.getChildNodes())
            indexValue = DomNodeHelper.getTextNodeValue(indexNode)
            indexPropertyValueHashMap.put(indexValue, propertyValue)
        size2 = indexPropertyValueHashMap.keySet().size()
        for index in range(0, size2):
            indexInt = int(index)
            propertyValue = indexPropertyValueHashMap.get(unicode(indexInt))
            self.propertyValueVector.add(propertyValue)
    

    def toHashMap(self):
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssPropertyValueData import CssPropertyValueData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        commonSeps = CommonSeps.getInstance()
        cssPropertyValueData = CssPropertyValueData.getInstance()
        hashMap = StdUtil.getInstance().createHashMap()
        stringBuffer = StringMaker()
        size = self.propertyValueVector.size()
        index = 0
        while index < size:
            value = self.propertyValueVector.get(index)
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append(cssPropertyValueData.NAME)
            stringBuffer.append(commonSeps.BRACKET_OPEN)
            stringBuffer.appendint(index)
            stringBuffer.append(commonSeps.BRACKET_CLOSE)
            hashMap.put(unicode(stringBuffer), value)
            index = index + 1 if index != 2147483647 else -2147483648
            index += 1
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssPropertyData import CssPropertyData
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssPropertyValueData import CssPropertyValueData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            hashMap = self.toHashMap()
            self.logUtil.putF("CssPropertyValues HashMap: " + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null"), self, "toXmlNode()")
        return getattr(ModDomHelper, "createNameValueIndexNodes_j4_2", ModDomHelper.createNameValueIndexNodes)(document, CssPropertyData.getInstance().VALUES, CssPropertyValueData.getInstance().NAME, self.propertyValueVector)
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.data.tree.dom.DomData import DomData
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


