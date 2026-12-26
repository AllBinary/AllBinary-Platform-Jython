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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.javax.microedition.lcdui.ItemStateListener import ItemStateListener
from ab.org.allbinary.game.state.GameStateCompositeInterface import GameStateCompositeInterface
from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
from ab.org.allbinary.thread.RunnableInterface import RunnableInterface


# Java interface
@java_inherited_overloads
class GameCanvasRunnableInterface(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(RunnableInterface, PaintableInterface, ItemStateListener, GameStateCompositeInterface))
    

    def getTitle(self):
        raise NotImplementedError()
    

    def isInitialized(self):
        raise NotImplementedError()
    

    def isPaused(self):
        raise NotImplementedError()
    

    def unPause(self):
        raise NotImplementedError()
    

    def pause(self):
        raise NotImplementedError()
    

    def isHighScoreSubmitted(self):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(highScoreSubmitted="bool")
    def setHighScoreSubmitted(self, highScoreSubmitted):
        raise NotImplementedError()
    

    # throws Exception
    def processGameOver(self):
        raise NotImplementedError()
    

    def isGameOver(self):
        raise NotImplementedError()
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        raise NotImplementedError()
    

    # throws Exception
    def getCurrentStateHashtable(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        raise NotImplementedError()
    

    # throws Exception
    def getLoadStateHashtable(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(hashtable="ABHashtable[object, object]")
    def setLoadStateHashtable(self, hashtable):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        raise NotImplementedError()
    

    def getType(self):
        raise NotImplementedError()
# from javax.microedition.lcdui.CommandListener import CommandListener
# from org.allbinary.util.ABHashtable import ABHashtable


