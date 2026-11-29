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



class DemoRunnable(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "demoGameMidlet" not in vars(self): self.demoGameMidlet = None
        if "startDemoGameMidletEvent" not in vars(self): self.startDemoGameMidletEvent = None
    

    def __init__(self, demoGameMidlet):
        from ab.org.allbinary.game.midlet.DemoGameMidletEvent import DemoGameMidletEvent
        from ab.org.allbinary.game.midlet.DemoGameMidletStateFactory import DemoGameMidletStateFactory
        DemoRunnable._init_fields(self)
        self.demoGameMidlet = demoGameMidlet
        self.startDemoGameMidletEvent = DemoGameMidletEvent(self.demoGameMidlet, DemoGameMidletStateFactory.getInstance().START_DEMO)
    

    def run(self):
        from ab.org.allbinary.game.midlet.DemoGameMidletEventHandler import DemoGameMidletEventHandler
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        try:
            self.logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().START_LABEL).append("GameCanvasRunnableInterface")), self, self.commonStrings.RUN)
            self.demoGameMidlet.commandAction(MyCommandsFactory.getInstance().SET_DISPLAYABLE, ProgressCanvasFactory.getInstance())
            self.demoGameMidlet.setGameCanvasRunnableInterface(self.demoGameMidlet.createDemoGameCanvasRunnableInterface())
            self.demoGameMidlet.demoSetup()
            DemoGameMidletEventHandler.getInstance().fireEvent(self.startDemoGameMidletEvent)
            self.demoGameMidlet.startGameCanvasRunnableInterface()
            self.demoGameMidlet.postDemoSetup()
            self.logUtil.putF(self.commonStrings.END_RUNNABLE, self, self.commonStrings.RUN)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings


