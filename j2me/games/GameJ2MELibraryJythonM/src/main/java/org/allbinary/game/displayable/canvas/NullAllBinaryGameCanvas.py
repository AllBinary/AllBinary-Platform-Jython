# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvasInterface import AllBinaryGameCanvasInterface


class NullAllBinaryGameCanvas(AllBinaryGameCanvasInterface):
    NULL_ALLBINARY_GAME_CANVAS = None
    

    def getLayerManager(self):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        raise RuntimeError()
    

    @java_hints(cmd="Command")
    def addCommand(self, cmd):
        from ab.javax.microedition.lcdui.Command import Command
        raise RuntimeError()
    

    def getHeight(self):
        raise RuntimeError()
    

    def getWidth(self):
        raise RuntimeError()
    

    @java_hints(cmd="Command")
    def removeCommand(self, cmd):
        from ab.javax.microedition.lcdui.Command import Command
        raise RuntimeError()
    

    @java_hints(l="CommandListener")
    def setCommandListener(self, l):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        raise RuntimeError()
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager


def _NullAllBinaryGameCanvas_NULL_ALLBINARY_GAME_CANVAS():
    return NullAllBinaryGameCanvas()

lazy_static(NullAllBinaryGameCanvas, "NULL_ALLBINARY_GAME_CANVAS", _NullAllBinaryGameCanvas_NULL_ALLBINARY_GAME_CANVAS)

