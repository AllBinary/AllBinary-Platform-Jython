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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.displayable.canvas.DemoGameBehavior import DemoGameBehavior


@java_inherited_overloads
class BaseGameBehavior(DemoGameBehavior):
    instanceC = None

    def __init__(self):
        super(BaseGameBehavior, self).__init__()
    

    @staticmethod
    def getInstance():
        return BaseGameBehavior.instanceC
    

    # throws Exception
    def init(self):
        from ab.org.allbinary.business.advertisement.GameAdStateFactory import GameAdStateFactory
        from ab.org.allbinary.game.GameAdState import GameAdState
        gameAdState = GameAdStateFactory.getInstance().getCurrentInstance()
        gameAdState.playingAdState()
    

    def pause(self, allBinaryGameCanvas):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.opengles.CurrentDisplayableFactory import CurrentDisplayableFactory
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        features = Features.getInstance()
        if features.isDefault(OpenGLFeatureFactory.getInstance().OPENGL_AS_GAME_THREAD):
            currentDisplayableFactory = CurrentDisplayableFactory.getInstance()
            currentDisplayableFactory.setRunnable(allBinaryGameCanvas.gamePauseRunnable)
    

    def unPause(self, allBinaryGameCanvas):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.opengles.CurrentDisplayableFactory import CurrentDisplayableFactory
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        if Features.getInstance().isDefault(OpenGLFeatureFactory.getInstance().OPENGL_AS_GAME_THREAD):
            currentDisplayableFactory = CurrentDisplayableFactory.getInstance()
            currentDisplayableFactory.setRunnable(allBinaryGameCanvas.gameRunnable)
            currentDisplayableFactory.setDisplayable(allBinaryGameCanvas)
    

    # throws Exception
    def updateTouch(self, allBinaryGameCanvas):
        allBinaryGameCanvas.updateTouch2()
    

    # throws Exception
    def updateScreenButtonPaintable(self, allBinaryGameCanvas):
        allBinaryGameCanvas.updateScreenButtonPaintable2()
    

    # throws Exception
    def setGameState(self, allBinaryGameCanvas):
        allBinaryGameCanvas.updateGameState()
    

    def removeAllGameKeyInputListeners(self, allBinaryGameCanvas):
        allBinaryGameCanvas.removeAllGameKeyInputListeners2()
    

    # throws Exception
    def updateEndGameProcessor(self, allBinaryGameCanvas):
        allBinaryGameCanvas.updateEndGameProcessor2()
    

    # throws Exception
    def buildGame(self, allBinaryGameCanvas):
        allBinaryGameCanvas.buildGame2()
    

    # throws Exception
    def run(self, allBinaryGameCanvas):
        allBinaryGameCanvas.run2()
    

    # throws Exception
    def setHighScore(self, abeClientInformation, allBinaryGameCanvas, name, score, autoSubmit, isLast):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        allBinaryGameCanvas.setHighScore2(abeClientInformation, name, score, autoSubmit, isLast)
# from org.allbinary.business.advertisement.GameAdStateFactory import GameAdStateFactory
# from org.allbinary.game.GameAdState import GameAdState
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.graphics.opengles.CurrentDisplayableFactory import CurrentDisplayableFactory
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface


def _BaseGameBehavior_instanceC():
    return BaseGameBehavior()

lazy_static(BaseGameBehavior, "instanceC", _BaseGameBehavior_instanceC)

