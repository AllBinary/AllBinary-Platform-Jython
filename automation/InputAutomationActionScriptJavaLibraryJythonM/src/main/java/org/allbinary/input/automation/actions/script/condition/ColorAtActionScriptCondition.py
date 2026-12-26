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
# package org.allbinary.input.automation.actions.script.condition

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.input.automation.actions.script.condition.BasicProfileActionScriptCondition import BasicProfileActionScriptCondition
from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionInterface import ColorAtActionScriptConditionInterface


@java_inherited_overloads
class ColorAtActionScriptCondition(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicProfileActionScriptCondition, ColorAtActionScriptConditionInterface))
    NAME = "If Color At"
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("colorAtActionScriptConditionJPanel", None)
        vars(self).setdefault("point", None)
        vars(self).setdefault("colorRangeInterface", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.media.image.analysis.ColorRange import ColorRange
        from ab.org.allbinary.media.image.analysis.ColorRangeInterface import ColorRangeInterface
        self.logUtil = LogUtil.getInstance()
        if "colorAtActionScriptConditionJPanel" not in vars(self): self.colorAtActionScriptConditionJPanel = None
        if "point" not in vars(self): self.point = None
        self.colorRangeInterface = ColorRange()

    def __init__(self, *args):
        if len(args) == 1:
            ColorAtActionScriptCondition._constructor1(self, *args)
        elif len(args) == 0:
            ColorAtActionScriptCondition._constructor0(self, *args)
    

    @java_hints(node="Node")
    def _constructor1(self, node):
        ColorAtActionScriptCondition._java_defaults(self)
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.w3c.dom.Node import Node
        from ab.org.w3c.dom.NodeList import NodeList
        super(ColorAtActionScriptCondition, self).__init__(ColorAtActionScriptCondition.NAME, node)
        ColorAtActionScriptCondition._init_fields(self)
        self.point = Point(0, 0)
        actionNode = DomSearchHelper.getNode(ColorAtActionScriptConditionData.NAME, node.getChildNodes())
        if actionNode is not None:
            nodeList = actionNode.getChildNodes()
            for index in range(0, nodeList.getLength()):
                childNode = nodeList.item(index)
                if java_compare_to(childNode.getNodeName(), ColorAtActionScriptConditionData.LOCATION_X) == 0:
                    locationX = DomNodeHelper.getTextNodeValue(childNode)
                    setattr(self.point, "x", int(locationX))
                elif java_compare_to(childNode.getNodeName(), ColorAtActionScriptConditionData.LOCATION_Y) == 0:
                    locationY = DomNodeHelper.getTextNodeValue(childNode)
                    setattr(self.point, "y", int(locationY))
                elif java_compare_to(childNode.getNodeName(), ColorAtActionScriptConditionData.MIN_RED) == 0:
                    string = DomNodeHelper.getTextNodeValue(childNode)
                    self.getColorRangeInterface().setMinRed(int(string))
                elif java_compare_to(childNode.getNodeName(), ColorAtActionScriptConditionData.MAX_RED) == 0:
                    string = DomNodeHelper.getTextNodeValue(childNode)
                    self.getColorRangeInterface().setMaxRed(int(string))
                elif java_compare_to(childNode.getNodeName(), ColorAtActionScriptConditionData.MIN_GREEN) == 0:
                    string = DomNodeHelper.getTextNodeValue(childNode)
                    self.getColorRangeInterface().setMinGreen(int(string))
                elif java_compare_to(childNode.getNodeName(), ColorAtActionScriptConditionData.MAX_GREEN) == 0:
                    string = DomNodeHelper.getTextNodeValue(childNode)
                    self.getColorRangeInterface().setMaxGreen(int(string))
                elif java_compare_to(childNode.getNodeName(), ColorAtActionScriptConditionData.MIN_BLUE) == 0:
                    string = DomNodeHelper.getTextNodeValue(childNode)
                    self.getColorRangeInterface().setMinBlue(int(string))
                elif java_compare_to(childNode.getNodeName(), ColorAtActionScriptConditionData.MAX_BLUE) == 0:
                    string = DomNodeHelper.getTextNodeValue(childNode)
                    self.getColorRangeInterface().setMaxBlue(int(string))
        else:
            raise Exception("Color At Action Script Condition Node Null")
        self.init()
    

    def _constructor0(self):
        ColorAtActionScriptCondition._java_defaults(self)
        super(ColorAtActionScriptCondition, self).__init__(ColorAtActionScriptCondition.NAME)
        ColorAtActionScriptCondition._init_fields(self)
        self.point = Point(0, 0)
        self.init()
    

    def init(self):
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionJPanel import ColorAtActionScriptConditionJPanel
        self.colorAtActionScriptConditionJPanel = ColorAtActionScriptConditionJPanel(self)
    

    def getPoint(self):
        return self.point
    

    @java_hints(point="Point")
    def setPoint(self, point):
        self.point = point
    

    def showDialog(self):
        self.colorAtActionScriptConditionJPanel.getColorAtActionJDialog().setVisible(True)
    

    def toHashMap(self):
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(ColorAtActionScriptConditionData.LOCATION_X, java_str(self.getPoint().x))
        hashMap.put(ColorAtActionScriptConditionData.LOCATION_Y, java_str(self.getPoint().y))
        hashMap.put(ColorAtActionScriptConditionData.MIN_RED, java_str(self.getColorRangeInterface().getMinRed()))
        hashMap.put(ColorAtActionScriptConditionData.MAX_RED, java_str(self.getColorRangeInterface().getMaxRed()))
        hashMap.put(ColorAtActionScriptConditionData.MIN_GREEN, java_str(self.getColorRangeInterface().getMinGreen()))
        hashMap.put(ColorAtActionScriptConditionData.MAX_GREEN, java_str(self.getColorRangeInterface().getMaxGreen()))
        hashMap.put(ColorAtActionScriptConditionData.MIN_BLUE, java_str(self.getColorRangeInterface().getMinBlue()))
        hashMap.put(ColorAtActionScriptConditionData.MAX_BLUE, java_str(self.getColorRangeInterface().getMaxBlue()))
        self.logUtil.putF("HashMap: " + (_js if [_js for _js in (unicode(hashMap),)][0] is not None else "null"), self, "toHashMap()")
        return hashMap
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.input.automation.actions.script.condition.ColorAtActionScriptConditionData import ColorAtActionScriptConditionData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        node = java_super_call(super(ColorAtActionScriptCondition, self), "toXmlNode", document)
        node.appendChild(getattr(ModDomHelper, "createNodeWithValueNodes_j3_1", ModDomHelper.createNodeWithValueNodes)(document, ColorAtActionScriptConditionData.NAME, self.toHashMap()))
        return node
    

    # throws Exception
    @java_hints(frame="long")
    def shouldProcess(self, frame):
        from ab.org.allbinary.graphics.color.ColorCacheFactory import ColorCacheFactory
        from ab.org.allbinary.graphics.color.ColorCacheable import ColorCacheable
        from ab.org.allbinary.input.media.image.capture.CapturedBufferedImagesCacheSingleton import CapturedBufferedImagesCacheSingleton
        from ab.org.allbinary.logic.util.cache.AutomaticCacheInterface import AutomaticCacheInterface
        from ab.org.allbinary.media.image.cache.BufferedImageFrameCacheable import BufferedImageFrameCacheable
        capturedBufferedImageCacheable = (CapturedBufferedImagesCacheSingleton.getInstance()).get((frame))
        bufferedImage = capturedBufferedImageCacheable.getBufferedImage()
        automaticCacheInterface = ColorCacheFactory.getInstance()
        colorInteger = int(bufferedImage.getRGB(self.getPoint().x, self.getPoint().y))
        colorCacheable = automaticCacheInterface.get(colorInteger)
        color = colorCacheable.getColor()
        if self.colorRangeInterface.isInRange(color):
            return java_super_call(super(ColorAtActionScriptCondition, self), "shouldProcess", frame)
        return False
    

    def log(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        message = unicode(StringMaker().append("getPoint(): ").append(unicode(self.getPoint())).append(CommonSeps.getInstance().NEW_LINE).append(unicode(self.getColorRangeInterface())))
        self.logUtil.putF(message, self, "log")
    

    def getColorRangeInterface(self):
        from ab.org.allbinary.media.image.analysis.ColorRangeInterface import ColorRangeInterface
        return self.colorRangeInterface
    

    @java_hints(colorRangeInterface="ColorRangeInterface")
    def setColorRangeInterface(self, colorRangeInterface):
        from ab.org.allbinary.media.image.analysis.ColorRangeInterface import ColorRangeInterface
        self.colorRangeInterface = colorRangeInterface
# from java.awt.Color import Color
# from java.awt.Point import Point
# from java.awt.image.BufferedImage import BufferedImage
# from java.util.HashMap import HashMap
# from org.allbinary.data.tree.dom.DomNodeHelper import DomNodeHelper
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.graphics.color.ColorCacheFactory import ColorCacheFactory
# from org.allbinary.graphics.color.ColorCacheable import ColorCacheable
# from org.allbinary.input.media.image.capture.CapturedBufferedImagesCacheSingleton import CapturedBufferedImagesCacheSingleton
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.util.cache.AutomaticCacheInterface import AutomaticCacheInterface
# from org.allbinary.media.image.analysis.ColorRange import ColorRange
# from org.allbinary.media.image.analysis.ColorRangeInterface import ColorRangeInterface
# from org.allbinary.media.image.cache.BufferedImageFrameCacheable import BufferedImageFrameCacheable
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.w3c.dom.NodeList import NodeList


