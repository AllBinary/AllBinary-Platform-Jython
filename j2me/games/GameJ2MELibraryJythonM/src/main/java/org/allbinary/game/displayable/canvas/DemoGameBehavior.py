# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class DemoGameBehavior(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self):
        DemoGameBehavior._init_fields(self)
    

    @staticmethod
    def getInstance():
        return DemoGameBehavior.instance
    

    # throws Exception
    def init(self):
        pass
    

    def pause(self, allBinaryGameCanvas):
        pass
    

    def unPause(self, allBinaryGameCanvas):
        pass
    

    # throws Exception
    def updateTouch(self, allBinaryGameCanvas):
        pass
    

    # throws Exception
    def updateScreenButtonPaintable(self, allBinaryGameCanvas):
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        allBinaryGameCanvas.setTouchPaintableP(NullPaintable.getInstance())
    

    # throws Exception
    def setGameState(self, allBinaryGameCanvas):
        pass
    

    def removeAllGameKeyInputListeners(self, allBinaryGameCanvas):
        pass
    

    # throws Exception
    def updateEndGameProcessor(self, allBinaryGameCanvas):
        pass
    

    # throws Exception
    def buildGame(self, allBinaryGameCanvas):
        pass
    

    # throws Exception
    def run(self, allBinaryGameCanvas):
        from ab.org.allbinary.game.GameTypeFactory import GameTypeFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        self.logUtil.putF(unicode(GameTypeFactory.getInstance().BOT), self, commonStrings.RUN)
    

    # throws Exception
    def setHighScore(self, abeClientInformation, allBinaryGameCanvas, name, score, autoSubmit, isLast):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        pass
# from org.allbinary.game.GameTypeFactory import GameTypeFactory
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonStrings import CommonStrings


def _DemoGameBehavior_instance():
    return DemoGameBehavior()

lazy_static(DemoGameBehavior, "instance", _DemoGameBehavior_instance)

