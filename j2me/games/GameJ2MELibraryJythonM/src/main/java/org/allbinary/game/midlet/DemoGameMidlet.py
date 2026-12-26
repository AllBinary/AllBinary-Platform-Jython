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
# package org.allbinary.game.midlet

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.org.allbinary.game.midlet.GameMidlet import GameMidlet


@java_inherited_overloads
class DemoGameMidlet(GameMidlet):
    _lock = threading.RLock()
    

    @java_hints(clientInformationFactory="ClientInformationFactory")
    def __init__(self, clientInformationFactory):
        from ab.org.allbinary.logic.system.security.licensing.ClientInformationFactory import ClientInformationFactory
        super(DemoGameMidlet, self).__init__(clientInformationFactory)
    

    # throws Exception
    def isContinue(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        hashtable = self.getStartStateHashtable()
        if hashtable is not None and hashtable.size() > 0:
            return True
        else:
            return False
    

    def getHighestLevel(self):
        return 1
    

    # throws Exception
    def createDemoGameCanvasRunnableInterface(self):
        from ab.org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface
        from ab.org.allbinary.game.displayable.canvas.NullGameCanvasRunnable import NullGameCanvasRunnable
        self.logUtil.putF(self.commonStrings.NOT_IMPLEMENTED, self, self.commonStrings.CREATE)
        return NullGameCanvasRunnable.NULL_GAME_CANVAS_RUNNABLE
    

    # throws Exception
    @java_hints(allBinaryGameLayerManager="AllBinaryGameLayerManager")
    def createGameCanvasRunnable(self, allBinaryGameLayerManager):
        from ab.org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface
        from ab.org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    def createGameCanvasRunnableInterface(self):
        from ab.org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface
        return self.createGameCanvasRunnable(self.createGameLayerManager())
    

    def demoSetup(self):
        pass
    

    def postDemoSetup(self):
        pass
    

    # throws Exception
    def setDemo(self):
        with self._lock:
            return DemoGameMidlet.__dict__["_setDemo_unlocked"].__get__(self, DemoGameMidlet)()

    def _setDemo_unlocked(self):
        from ab.org.allbinary.game.midlet.DemoRunnable import DemoRunnable
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.thread.PrimaryThreadPool import PrimaryThreadPool
        self.logUtil.putF(self.commonStrings.START, self, "setDemo")
        progressCanvas = ProgressCanvasFactory.getInstance()
        progressCanvas.start()
        PrimaryThreadPool.getInstance().runTask(DemoRunnable(self))
    

    # throws Exception
    def createGame(self):
        with self._lock:
            return DemoGameMidlet.__dict__["_createGame_unlocked"].__get__(self, DemoGameMidlet)()

    def _createGame_unlocked(self):
        from ab.org.allbinary.game.midlet.CreateGameRunnable import CreateGameRunnable
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.thread.PrimaryThreadPool import PrimaryThreadPool
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        CREATE_GAME = "createGame"
        self.logUtil.putF(self.commonStrings.START, self, CREATE_GAME)
        progressCanvas = ProgressCanvasFactory.getInstance()
        progressCanvas.start()
        hashtable = self.getStartStateHashtable()
        self.setStartStateHashtable(StdUtil.getInstance().NULL_TABLE)
        PrimaryThreadPool.getInstance().runTask(CreateGameRunnable(self, hashtable))
        self.logUtil.putF(self.commonStrings.END, self, CREATE_GAME)
    

    def isReady(self):
        return True
# from org.allbinary.game.displayable.canvas.GameCanvasRunnableInterface import GameCanvasRunnableInterface
# from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.system.security.licensing.ClientInformationFactory import ClientInformationFactory
# from org.allbinary.thread.PrimaryThreadPool import PrimaryThreadPool
# from org.allbinary.game.displayable.canvas.NullGameCanvasRunnable import NullGameCanvasRunnable
# from org.allbinary.util.ABHashtable import ABHashtable


