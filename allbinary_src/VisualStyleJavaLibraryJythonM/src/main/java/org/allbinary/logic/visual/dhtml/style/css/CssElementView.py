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
# package org.allbinary.logic.visual.dhtml.style.css

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class CssElementView(DomNodeInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.TITLE = "title"
        self.DESCRIPTION = "description"
        if "value" not in vars(self): self.value = None
        if "title" not in vars(self): self.title = None
        if "description" not in vars(self): self.description = None
        if "cssElementVector" not in vars(self): self.cssElementVector = None
        if "cssPropertyVector" not in vars(self): self.cssPropertyVector = None

    def __init__(self, *args):
        if len(args) == 0:
            CssElementView._constructor0(self, *args)
        elif len(args) == 1:
            CssElementView._constructor1(self, *args)
    

    def _constructor0(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        CssElementView._init_fields(self)
        self.cssPropertyVector = BasicArrayListD()
        stringUtil = StringUtil.getInstance()
        self.title = stringUtil.EMPTY_STRING
        self.description = stringUtil.EMPTY_STRING
        self.value = stringUtil.EMPTY_STRING
    

    @java_hints(node="Node")
    def _constructor1(self, node):
        from ab.org.allbinary.logic.visual.dhtml.style.css.CssElementData import CssElementData
        from ab.org.allbinary.logic.visual.dhtml.style.css.CssElementsValidationFactory import CssElementsValidationFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.data.tree.dom.DomData import DomData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.visual.dhtml.style.css.property.CssPropertiesValidationFactory import CssPropertiesValidationFactory
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        CssElementView._init_fields(self)
        try:
            valueNode = DomSearchHelper.getNode(DomData.VALUE, node.getChildNodes())
            self.value = DomNodeHelper.getTextNodeValue(valueNode)
            titleValueNode = DomSearchHelper.getNodeNoThrow(self.TITLE, node.getChildNodes())
            if titleValueNode is not None:
                self.title = DomNodeHelper.getTextNodeValue(titleValueNode)
            else:
                stringUtil = StringUtil.getInstance()
                self.title = stringUtil.EMPTY_STRING
            descriptionValueNode = DomSearchHelper.getNodeNoThrow(self.DESCRIPTION, node.getChildNodes())
            if descriptionValueNode is not None:
                self.description = DomNodeHelper.getTextNodeValue(descriptionValueNode)
            else:
                self.description = StringUtil.getInstance().EMPTY_STRING
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF(unicode(StringMaker().append("Value: ").append(self.value).append("\nTitle: ").append(self.title).append("\nDescription: ").append(self.description)), self, self.commonStrings.CONSTRUCTOR)
            cssElementStyleNodeVector = DomSearchHelper.getAllNodes(CssElementData.getInstance().NAME, node.getChildNodes())
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Child Css Elements: " + unicode(cssElementStyleNodeVector.size()), self, "CssElementView()")
            self.cssElementVector = getattr(CssElementsValidationFactory, "getInstance_j1_1", CssElementsValidationFactory.getInstance)(cssElementStyleNodeVector)
            nodeList = node.getChildNodes()
            self.cssPropertyVector = getattr(CssPropertiesValidationFactory, "getInstance_j1_1", CssPropertiesValidationFactory.getInstance)(nodeList)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put(unicode(StringMaker().append("Value: ").append(self.value).append("\nTitle: ").append(self.title).append("\nDescription: ").append(self.description)), self, self.commonStrings.CONSTRUCTOR, e)
            raise Exception("CssElementView")
    

    def getValue(self):
        return self.value
    

    def toHashMap(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.DomData import DomData
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(DomData.VALUE, self.value)
        hashMap.put(self.TITLE, self.title)
        hashMap.put(self.DESCRIPTION, self.description)
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.logic.visual.dhtml.style.css.CssElementData import CssElementData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        hashMap = self.toHashMap()
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("CssView HashMap: " + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null"), self, "toXmlNode")
        node = getattr(ModDomHelper, "createNodeWithValueNodes_j3_1", ModDomHelper.createNodeWithValueNodes)(document, CssElementData.getInstance().NAME, hashMap)
        size = self.cssPropertyVector.size()
        for index in range(0, size):
            cssPropertyDomNodeInterface = self.cssPropertyVector.get(index)
            node.appendChild(cssPropertyDomNodeInterface.toXmlNode(document))
        size2 = self.cssElementVector.size()
        for index in range(0, size2):
            cssElementDomNodeInterface = self.cssElementVector.get(index)
            node.appendChild(cssElementDomNodeInterface.toXmlNode(document))
        return node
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
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.visual.dhtml.style.css.property.CssPropertiesValidationFactory import CssPropertiesValidationFactory
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


