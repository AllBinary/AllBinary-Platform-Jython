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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class CreateGameRunnable(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "demoGameMidlet" not in vars(self): self.demoGameMidlet = None
        if "hashtable" not in vars(self): self.hashtable = None
        if "startGameMidletEvent" not in vars(self): self.startGameMidletEvent = None
    

    @java_hints(demoGameMidlet="DemoGameMidlet", hashtable="ABHashtable[object, object]")
    def __init__(self, demoGameMidlet, hashtable):
        from ab.org.allbinary.game.midlet.DemoGameMidletEvent import DemoGameMidletEvent
        from ab.org.allbinary.game.midlet.DemoGameMidletStateFactory import DemoGameMidletStateFactory
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        CreateGameRunnable._init_fields(self)
        self.demoGameMidlet = demoGameMidlet
        self.hashtable = hashtable
        self.startGameMidletEvent = DemoGameMidletEvent(self, DemoGameMidletStateFactory.getInstance().START_GAME)
    

    def run(self):
        from ab.org.allbinary.game.midlet.DemoGameMidletEventHandler import DemoGameMidletEventHandler
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
        try:
            self.logUtil.putF(self.commonStrings.START_RUNNABLE, self, self.commonStrings.RUN)
            progressCanvas = ProgressCanvasFactory.getInstance()
            self.demoGameMidlet.commandAction(MyCommandsFactory.getInstance().SET_DISPLAYABLE, progressCanvas)
            self.demoGameMidlet.stopGameCanvasRunnableInterface()
            self.demoGameMidlet.setGameCanvasRunnableInterface(self.demoGameMidlet.createGameCanvasRunnableInterface())
            self.demoGameMidlet.getGameCanvasRunnableInterface().setLoadStateHashtable(self.hashtable)
            self.demoGameMidlet.startGameCanvasRunnableInterface()
            DemoGameMidletEventHandler.getInstance().fireEvent(self.startGameMidletEvent)
            self.logUtil.putF(self.commonStrings.END_RUNNABLE, self, self.commonStrings.RUN)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable


