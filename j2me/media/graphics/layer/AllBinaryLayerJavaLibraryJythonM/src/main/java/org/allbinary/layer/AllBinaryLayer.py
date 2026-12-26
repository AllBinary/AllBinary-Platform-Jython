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
# package org.allbinary.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.layer.Layer import Layer
from ab.org.allbinary.layer.LayerInterface import LayerInterface


@java_inherited_overloads
class AllBinaryLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Layer, LayerInterface))
    NULL_ALLBINARY_LAYER = None
    TYPE = "Type: "
    def _java_defaults(self):
        vars(self).setdefault("viewPositionEvent", None)
        vars(self).setdefault("halfWidth", 0)
        vars(self).setdefault("halfHeight", 0)
        vars(self).setdefault("name", None)
        vars(self).setdefault("viewPosition", None)

    def _init_fields(self):
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        from ab.org.allbinary.view.event.ViewPositionEvent import ViewPositionEvent
        self.viewPositionEvent = ViewPositionEvent(self)
        if "halfWidth" not in vars(self): self.halfWidth = 0
        if "halfHeight" not in vars(self): self.halfHeight = 0
        if "name" not in vars(self): self.name = None
        self.viewPosition = ViewPositionBase.NULL_VIEW_POSITION
    

    @java_hints(name="str", rectangle="Rectangle", viewPosition="ViewPositionBase")
    def __init__(self, name, rectangle, viewPosition):
        AllBinaryLayer._java_defaults(self)
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        super(AllBinaryLayer, self).__init__(rectangle.getWidth(), rectangle.getHeight())
        AllBinaryLayer._init_fields(self)
        localName = None
        localName = unicode(StringMaker().append(name).append(CommonSeps.getInstance().COLON).append(format((TsUtil.getInstance().hashCode(self)) & 0xFFFFFFFF, "x")))
        self.name = localName
        point = rectangle.getPoint()
        self.setPosition(point.getX(), point.getY(), point.getZ())
        self.setHalfWidth((int(self.getWidth()) >> (int(1) & 31)))
        self.setHalfHeight((int(self.getHeight()) >> (int(1) & 31)))
        self.viewPosition = viewPosition
        self.viewPosition.setAllbinaryLayer(self)
    

    @java_hints(x="int", y="int", z="int")
    def setPosition(self, x, y, z):
        java_super_call(super(AllBinaryLayer, self), "setPosition", x, y, z)
    

    @java_hints(dx="int", dy="int", dz="int")
    def moveDXYZ(self, dx, dy, dz):
        java_super_call(super(AllBinaryLayer, self), "moveDXYZ", dx, dy, dz)
    

    def getXP(self):
        return java_super_call(super(AllBinaryLayer, self), "getXP")
    

    def getYP(self):
        return java_super_call(super(AllBinaryLayer, self), "getYP")
    

    def getZP(self):
        return java_super_call(super(AllBinaryLayer, self), "getZP")
    

    def getWidth(self):
        return java_super_call(super(AllBinaryLayer, self), "getWidth")
    

    def getHeight(self):
        return java_super_call(super(AllBinaryLayer, self), "getHeight")
    

    @java_hints(visible="bool")
    def setVisible(self, visible):
        java_super_call(super(AllBinaryLayer, self), "setVisible", visible)
    

    def isVisible(self):
        return java_super_call(super(AllBinaryLayer, self), "isVisible")
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(AllBinaryLayer, self), "paint", graphics)
    

    # throws Exception
    @java_hints(layerManagerEvent="ViewPositionEvent")
    def onChangeEvent(self, layerManagerEvent):
        from ab.org.allbinary.view.event.ViewPositionEvent import ViewPositionEvent
        pass
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    # throws Exception
    def release(self):
        pass
    

    def getX2(self):
        return (_jw if [_jw for _jw in (self.getXP() + self.getWidth(),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def getY2(self):
        return (_jw if [_jw for _jw in (self.getYP() + self.getHeight(),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def getZ2(self):
        return int((self.getZP() + self.getDepth()))
    

    def getName(self):
        return self.name
    

    @java_hints(halfWidth="int")
    def setHalfWidth(self, halfWidth):
        self.halfWidth = halfWidth
    

    def getHalfWidth(self):
        return self.halfWidth
    

    @java_hints(halfHeight="int")
    def setHalfHeight(self, halfHeight):
        self.halfHeight = halfHeight
    

    def getHalfHeight(self):
        return self.halfHeight
    

    def getHalfDepth(self):
        return java_idiv(int(self.getDepth()), 2)
    

    def getViewPosition(self):
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        return self.viewPosition
    

    @java_hints(viewPosition="ViewPositionBase")
    def setViewPosition(self, viewPosition):
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        self.viewPosition = viewPosition
    

    def getGroupInterface(self):
        from ab.org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
        from ab.org.allbinary.game.identification.Group import Group
        return BasicGroupFactory.getInstance().NONE_ARRAY
    

    def implmentsTickableInterface(self):
        return False
    

    def implmentsGameInputInterface(self):
        return False
    

    def implmentsArtificialIntelligenceCompositeInterface(self):
        return False
    

    def implmentsCollidableInterface(self):
        return False
    

    def implementsThreedInterface(self):
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
        return java_predicate(OpenGLFeatureUtil.getInstance(), "isAnyThreed")
    

    def getType(self):
        return -1
    

    def getMultiPlayerType(self):
        return -1
    

    @java_hints(stringBuffer="StringMaker")
    def toStringAppend(self, stringBuffer):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.math.PositionStrings import PositionStrings
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        commonSeps = CommonSeps.getInstance()
        positionStrings = PositionStrings.getInstance()
        commonLabels = CommonLabels.getInstance()
        stringBuffer.append(self.getName())
        stringBuffer.append(commonSeps.COLON)
        stringBuffer.append(AllBinaryLayer.TYPE)
        stringBuffer.appendint(self.getType())
        stringBuffer.append(commonSeps.SPACE)
        stringBuffer.append(positionStrings.X_LABEL)
        stringBuffer.appendint(self.getXP())
        stringBuffer.append(commonSeps.SPACE)
        stringBuffer.append(positionStrings.Y_LABEL)
        stringBuffer.appendint(self.getYP())
        stringBuffer.append(commonSeps.SPACE)
        stringBuffer.append(positionStrings.Z_LABEL)
        stringBuffer.appendint(self.getZP())
        stringBuffer.append(commonSeps.SPACE)
        stringBuffer.append(commonLabels.WIDTH_LABEL)
        stringBuffer.appendint(self.getWidth())
        stringBuffer.append(commonSeps.SPACE)
        stringBuffer.append(commonLabels.HEIGHT_LABEL)
        stringBuffer.appendint(self.getHeight())
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        self.toStringAppend(stringBuffer)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.identification.BasicGroupFactory import BasicGroupFactory
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.RectangleFactory import RectangleFactory
# from org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.math.PositionStrings import PositionStrings
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.view.ViewPositionBase import ViewPositionBase
# from org.allbinary.view.event.ViewPositionEvent import ViewPositionEvent


def _AllBinaryLayer_NULL_ALLBINARY_LAYER():
    from ab.org.allbinary.graphics.RectangleFactory import RectangleFactory
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
    return AllBinaryLayer(StringUtil.getInstance().EMPTY_STRING, RectangleFactory.SINGLETON, ViewPositionBase.NULL_VIEW_POSITION)

lazy_static(AllBinaryLayer, "NULL_ALLBINARY_LAYER", _AllBinaryLayer_NULL_ALLBINARY_LAYER)

