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
# package org.allbinary.game.layer.special

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface


# Java interface
@java_inherited_overloads
class SpecialGameInputInterface(PaintableInterface):
    

    # throws Exception
    def up(self):
        raise NotImplementedError()
    

    # throws Exception
    def down(self):
        raise NotImplementedError()
    

    # throws Exception
    def right(self):
        raise NotImplementedError()
    

    # throws Exception
    def left(self):
        raise NotImplementedError()
    

    # throws Exception
    def strafeLeft(self):
        raise NotImplementedError()
    

    # throws Exception
    def strafeRight(self):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
    def fire(self, layerManager, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
    def special1(self, layerManager, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
    def special2(self, layerManager, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
    def special3(self, layerManager, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
    def special4(self, layerManager, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(layerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent")
    def special5(self, layerManager, gameKeyEvent):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        raise NotImplementedError()
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


