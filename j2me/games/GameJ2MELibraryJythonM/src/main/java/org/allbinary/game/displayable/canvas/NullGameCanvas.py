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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas


@java_inherited_overloads
class NullGameCanvas(AllBinaryGameCanvas):
    instance = None
    NO_GAME = "No Background Game"
    TYPE = 1
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("runningNull", False)

    def _init_fields(self):
        self.runningNull = True
    

    @staticmethod
    def createNull():
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            return NullGameCanvas(AllBinaryGameLayerManager.getNullInstance())
        except Exception as e:
            LogUtil.getInstance().put(CommonStrings.getInstance().EXCEPTION, "NullGameCanvas", CommonStrings.getInstance().GET_INSTANCE, e)
            raise RuntimeError()
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if NullGameCanvas.instance is NullUtil.getInstance().NULL_OBJECT:
            NullGameCanvas.instance = NullGameCanvas.createNull()
        return NullGameCanvas.instance
    

    # throws Exception
    @staticmethod
    @java_hints(gameLayerManager="AllBinaryGameLayerManager")
    def createCanvas(gameLayerManager):
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        nullGameCanvas = NullGameCanvas(gameLayerManager)
        nullGameCanvas.setInitialized(True)
        nullGameCanvas.setTitle(NullGameCanvas.NO_GAME)
        return nullGameCanvas
    

    @java_hints(gameLayerManager="AllBinaryGameLayerManager")
    def __init__(self, gameLayerManager):
        NullGameCanvas._java_defaults(self)
        from ab.javax.microedition.lcdui.NullCommandListener import NullCommandListener
        from ab.org.allbinary.game.init.BasicBuildGameInitializerFactory import BasicBuildGameInitializerFactory
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        from ab.org.allbinary.game.score.NoHighScoresFactory import NoHighScoresFactory
        super(NullGameCanvas, self).__init__(NullCommandListener.NULL_COMMAND_LISTENER, gameLayerManager, NoHighScoresFactory.getInstance(), BasicBuildGameInitializerFactory.NULL_BASE_BUILD_GMAE_INITIALIZER_FACTORY, False)
        NullGameCanvas._init_fields(self)
        java_super_call(super(NullGameCanvas, self), "setWait", 1200)
    

    def isGameOver(self):
        with self._lock:
            return NullGameCanvas.__dict__["_isGameOver_unlocked"].__get__(self, NullGameCanvas)()

    def _isGameOver_unlocked(self):
        return False
    

    @java_hints(running="bool")
    def setRunning(self, running):
        self.runningNull = running
    

    def isRunning(self):
        with self._lock:
            return NullGameCanvas.__dict__["_isRunning_unlocked"].__get__(self, NullGameCanvas)()

    def _isRunning_unlocked(self):
        return self.runningNull
    

    def pause(self):
        with self._lock:
            return NullGameCanvas.__dict__["_pause_unlocked"].__get__(self, NullGameCanvas)()

    def _pause_unlocked(self):
        self.setPaused(True)
    

    def unPause(self):
        with self._lock:
            return NullGameCanvas.__dict__["_unPause_unlocked"].__get__(self, NullGameCanvas)()

    def _unPause_unlocked(self):
        self.setPaused(False)
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        self.removeAllCommands()
        self.setCommandListener(cmdListener)
    

    # throws Exception
    @java_hints(isProgress="bool")
    def buildGameInit(self, isProgress):
        pass
    

    @java_hints(graphics="Graphics")
    def draw(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def run(self):
        try:
            self.logUtil.putF(self.commonStrings.START_RUNNABLE, self, self.commonStrings.RUN)
            self.logUtil.putF(self.commonStrings.END_RUNNABLE, self, self.commonStrings.RUN)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
    

    def getType(self):
        return NullGameCanvas.TYPE
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.NullCommandListener import NullCommandListener
# from org.allbinary.game.init.BasicBuildGameInitializerFactory import BasicBuildGameInitializerFactory
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.game.score.NoHighScoresFactory import NoHighScoresFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _NullGameCanvas_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(NullGameCanvas, "instance", _NullGameCanvas_instance)

