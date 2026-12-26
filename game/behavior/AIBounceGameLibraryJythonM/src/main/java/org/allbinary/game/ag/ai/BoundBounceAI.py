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
# package org.allbinary.game.ag.ai

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.ai.BasicAI import BasicAI


@java_inherited_overloads
class BoundBounceAI(BasicAI):
    def _java_defaults(self):
        vars(self).setdefault("currentRelativeAngle", 0)
        vars(self).setdefault("layerBounds", None)
        vars(self).setdefault("boundsVisitorInterface", None)

    def _init_fields(self):
        self.currentRelativeAngle = 0
        if "layerBounds" not in vars(self): self.layerBounds = None
        if "boundsVisitorInterface" not in vars(self): self.boundsVisitorInterface = None
    

    @java_hints(ownerLayerInterface="AllBinaryLayer", gameInput="GameInput", layerBounds="LayerBounds", boundsVisitorInterface="BoundsVisitorInterface")
    def __init__(self, ownerLayerInterface, gameInput, layerBounds, boundsVisitorInterface):
        BoundBounceAI._java_defaults(self)
        from ab.org.allbinary.bounds.BoundsVisitorInterface import BoundsVisitorInterface
        from ab.org.allbinary.bounds.LayerBounds import LayerBounds
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(BoundBounceAI, self).__init__(ownerLayerInterface, gameInput)
        BoundBounceAI._init_fields(self)
        self.layerBounds = layerBounds
        self.boundsVisitorInterface = boundsVisitorInterface
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        rectange = self.layerBounds.getRectangleP()
        graphics.drawRect(rectange.getPoint().getX(), rectange.getPoint().getY(), rectange.getWidth(), rectange.getHeight())
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processAI(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        self.layerBounds.visit(self.boundsVisitorInterface)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.bounds.BoundsVisitorInterface import BoundsVisitorInterface
# from org.allbinary.bounds.LayerBounds import LayerBounds
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


