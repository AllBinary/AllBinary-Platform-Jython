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
# package org.allbinary.game.health

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.health.HealthBarAnimation import HealthBarAnimation


@java_inherited_overloads
class HealthBarThreedAnimation(HealthBarAnimation):
    def _java_defaults(self):
        vars(self).setdefault("rectangle", None)
        vars(self).setdefault("basicColorFactory", None)
        vars(self).setdefault("object3dProcessor", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.threed.min3d.renderer.Object3dProcessorUtil import Object3dProcessorUtil
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        if "rectangle" not in vars(self): self.rectangle = None
        self.basicColorFactory = BasicColorFactory.getInstance()
        self.object3dProcessor = Object3dProcessorUtil.getInstance().getInstanceObject3dProcessor()
    

    @java_hints(layerInterface="AllBinaryLayer", location="int")
    def __init__(self, layerInterface, location):
        HealthBarThreedAnimation._java_defaults(self)
        from ab.min3d.objectPrimitives.Rectangle import Rectangle
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(HealthBarThreedAnimation, self).__init__(layerInterface, location)
        HealthBarThreedAnimation._init_fields(self)
        self.basicColor = self.basicColorFactory.GREEN
        self.colorP = int(self.basicColor)
        self.rectangle = Rectangle(0.0, 0.0, 1, 1, self.basicColor)
        self.rectangle.setDoubleSidedEnabled(True)
        self.rectangle.setNormalsEnabled(False)
        self.rectangle.setTexturesEnabled(False)
    

    def updateColor(self):
        from ab.min3d.core.ColorBufferList import ColorBufferList
        colorBufferList = self.rectangle.getVertices().getColor4BufferList()
        size = colorBufferList.size()
        index = size
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            colorBufferList.set(index, self.basicColor)
    

    def updateSize(self):
        from ab.min3d.core.Number3dBufferList import Number3dBufferList
        number3dBufferList = self.rectangle.getVertices().getPointsOnFacesNumber3dBufferList()
        width = self.x2
        height = (_jw if [_jw for _jw in (self.thickness * 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        segsH = 1
        segsW = 1
        row = 0
        col = 0
        w = float(java_idiv(width, segsW))
        h = float(java_idiv(height, segsH))
        width5 = float(width) / 2.0
        height5 = float(height) / 2.0
        index = 0
        for row in range(0, segsH + 1):
            for col in range(0, segsW + 1):
                number3dBufferList.set(([index for index in (index + 1,)][0] - 1 if index < 1073741823 else ([index for index in (index + 1,)][0] - 1 if index != 2147483647 else [index for index in (-2147483648,)][0] + 4294967295)), float(col) * w - width5, float(row) * h - height5, 0.0)
    

    @java_hints(newX2="int")
    def onHealthChange(self, newX2):
        java_super_call(super(HealthBarThreedAnimation, self), "onHealthChange", newX2)
        self.updateColor()
        self.updateSize()
    

    @java_hints(graphics="Graphics", x="int", y="int", z="int")
    def paintThreedXYZ(self, graphics, x, y, z):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.min3d.vos.Number3d import Number3d
        from ab.org.allbinary.device.OpenGLESGraphics import OpenGLESGraphics
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        openGLESGraphics = graphics
        gl = openGLESGraphics.getGl10()
        viewPosition = self.allbinaryLayer.getViewPosition()
        positionNumber3d = self.rectangle.getPosition()
        positionNumber3d.x = -float(viewPosition.getX())
        positionNumber3d.z = -float(viewPosition.getY())
        positionNumber3d.y = viewPosition.getZ() + self.allbinaryLayer.getHeight()
        self.object3dProcessor.drawObject(gl, self.rectangle)
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.lcdui.Graphics import Graphics
# from min3d.core.ColorBufferList import ColorBufferList
# from min3d.core.Number3dBufferList import Number3dBufferList
# from min3d.objectPrimitives.Rectangle import Rectangle
# from min3d.vos.Number3d import Number3d
# from org.allbinary.device.OpenGLESGraphics import OpenGLESGraphics
# from org.allbinary.graphics.threed.min3d.renderer.Object3dProcessor import Object3dProcessor
# from org.allbinary.graphics.threed.min3d.renderer.Object3dProcessorUtil import Object3dProcessorUtil
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.view.ViewPositionBase import ViewPositionBase


