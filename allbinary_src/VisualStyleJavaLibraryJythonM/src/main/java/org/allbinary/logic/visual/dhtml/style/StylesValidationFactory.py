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
# package org.allbinary.logic.visual.dhtml.style

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class StylesValidationFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance_j0():
        return StylesValidationFactory.instance
    

    def __init__(self):
        StylesValidationFactory._init_fields(self)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(document="Document")
    def getInstance_j1_1(self, document):
        from ab.org.allbinary.logic.visual.dhtml.style.StylesData import StylesData
        from ab.org.allbinary.logic.visual.dhtml.style.StyleData import StyleData
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
        from ab.org.allbinary.logic.visual.dhtml.style.css.CssElementData import CssElementData
        from ab.org.allbinary.logic.visual.dhtml.style.css.CssElementsValidationFactory import CssElementsValidationFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        commonStrings = CommonStrings.getInstance()
        nodeList = document.getElementsByTagName(StylesData.getInstance().NAME)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Style Present: " + (_js if [_js for _js in (XmlDocumentHelper.toString(document),)][0] is not None else "null"), self, commonStrings.GET_INSTANCE)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Styles Present: " + java_str(nodeList.getLength()), self, commonStrings.GET_INSTANCE)
        index = 0
        while index < nodeList.getLength():
            stylesNode = nodeList.item(index)
            styleNodeList = DomSearchHelper.getAllNodes(StyleData.getInstance().NAME, stylesNode.getChildNodes())
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.putF("Number Of Style Nodes Present: " + unicode(styleNodeList.size()), self, commonStrings.GET_INSTANCE)
            styleNodesIndex = 0
            while styleNodesIndex < styleNodeList.size():
                styleNode = styleNodeList.get(styleNodesIndex)
                cssElementStyleNodeList = DomSearchHelper.getAllNodes(CssElementData.getInstance().NAME, styleNode.getChildNodes())
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("Number Of Element Nodes Present: " + unicode(cssElementStyleNodeList.size()), self, commonStrings.GET_INSTANCE)
                return getattr(CssElementsValidationFactory, "getInstance_j1_1", CssElementsValidationFactory.getInstance)(cssElementStyleNodeList)
                styleNodesIndex += 1
            index += 1
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("No Style Present", self, commonStrings.GET_INSTANCE)
        return BasicArrayListD()
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(hashMap="HashMap")
    def getInstance_j1_2(hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.communication.http.request.NameSpaceRequestParamData import NameSpaceRequestParamData
        from ab.org.w3c.dom.Document import Document
        stylesDocument = hashMap.get(NameSpaceRequestParamData.DOCUMENT)
        return StylesValidationFactory.getInstance_j0()
            .getInstance(stylesDocument)

    def getInstance(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "Document" for base in type(args[0]).__mro__)):
            return StylesValidationFactory.__dict__["getInstance_j1_1"].__get__(self, StylesValidationFactory)(*args)
        if len(args) == 1:
            return StylesValidationFactory.__dict__["getInstance_j1_2"].__get__(self, StylesValidationFactory)(*args)
        implementation = StylesValidationFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, StylesValidationFactory)(*args)
        return super(StylesValidationFactory, self).getInstance(*args)
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.document.XmlDocumentHelper import XmlDocumentHelper
# from org.allbinary.logic.communication.http.request.NameSpaceRequestParamData import NameSpaceRequestParamData
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.visual.dhtml.style.css.CssElementData import CssElementData
# from org.allbinary.logic.visual.dhtml.style.css.CssElementsValidationFactory import CssElementsValidationFactory
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _StylesValidationFactory_instance():
    return StylesValidationFactory()

lazy_static(StylesValidationFactory, "instance", _StylesValidationFactory_instance)

