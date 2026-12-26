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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.input.PlayerGameInputCompositeInterface import PlayerGameInputCompositeInterface
from ab.org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer


@java_inherited_overloads
class PlayerGameInputGameLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AllBinaryGameLayer, PlayerGameInputCompositeInterface))
    def _java_defaults(self):
        vars(self).setdefault("playerGameInput", None)

    def _init_fields(self):
        if "playerGameInput" not in vars(self): self.playerGameInput = None
    

    @java_hints(playerInputId="int")
    def __init__(self, playerInputId):
        PlayerGameInputGameLayer._java_defaults(self)
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.view.StaticViewPosition import StaticViewPosition
        super(PlayerGameInputGameLayer, self).__init__(StringUtil.getInstance().EMPTY_STRING, Rectangle(PointFactory.getInstance().ZERO_ZERO, 0, 0), StaticViewPosition(0, 0, 0))
        PlayerGameInputGameLayer._init_fields(self)
        self.playerGameInput = PlayerGameInput(self.getGameKeyEventList(), BasicArrayListD(), playerInputId)
        canvasStrings = CanvasStrings.getInstance()
        self.logUtil.putF("Danger Danger Danger: Should Not Be Called Except For Testing Input", self, canvasStrings.PAINT)
    

    def getPlayerGameInput(self):
        from ab.org.allbinary.game.input.PlayerGameInput import PlayerGameInput
        return self.playerGameInput
    

    def initInputProcessors(self):
        pass
    

    # throws Exception
    @java_hints(myManager="AllBinaryLayerManager")
    def processInput(self, myManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.input.PlayerGameInput import PlayerGameInput
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.view.StaticViewPosition import StaticViewPosition


