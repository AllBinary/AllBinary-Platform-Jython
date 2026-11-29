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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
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
    

    def __init__(self, layerInterface, location):
        HealthBarThreedAnimation._java_defaults(self)
        from ab.min3d.objectPrimitives.Rectangle import Rectangle
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(HealthBarThreedAnimation, self).__init__(layerInterface, location)
        HealthBarThreedAnimation._init_fields(self)
        self.basicColor = self.basicColorFactory.GREEN
        self.colorP = int(self.basicColor)
        self.rectangle = Rectangle(0, 0, 1, 1, self.basicColor)
        self.rectangle.setDoubleSidedEnabled(True)
        self.rectangle.setNormalsEnabled(False)
        self.rectangle.setTexturesEnabled(False)
    

    def updateColor(self):
        from ab.min3d.core.ColorBufferList import ColorBufferList
        colorBufferList = self.rectangle.getVertices().getColor4BufferList()
        size = colorBufferList.size()
        index = size
        while True:
            index = index - 1
            if not (index >= 0): break
            colorBufferList.set(index, self.basicColor)
    

    def updateSize(self):
        from ab.min3d.core.Number3dBufferList import Number3dBufferList
        number3dBufferList = self.rectangle.getVertices().getPointsOnFacesNumber3dBufferList()
        width = self.x2
        height = self.thickness * 2
        segsH = 1
        segsW = 1
        row = 0
        col = 0
        w = float(int(width / segsW))
        h = float(int(height / segsH))
        width5 = float(width) / 2.0
        height5 = float(height) / 2.0
        index = 0
        for row in range(0, segsH + 1):
            for col in range(0, segsW + 1):
                index = index + 1
                number3dBufferList.set((index - 1), float(col) * w - width5, float(row) * h - height5, 0.0)
    

    def onHealthChange(self, newX2):
        java_super_call(super(HealthBarThreedAnimation, self), "onHealthChange", newX2)
        self.updateColor()
        self.updateSize()
    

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


