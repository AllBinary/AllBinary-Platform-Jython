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
# package org.allbinary.business.advertisement

from __future__ import absolute_import, division, print_function, unicode_literals



class GameAdStateBase(object):

    def _init_fields(self):
        if "adConfigurationP" not in vars(self): self.adConfigurationP = None
        self.advertisementsP = Advertisements()
        if "okayToShowAdsP" not in vars(self): self.okayToShowAdsP = False
    

    def __init__(self, adConfiguration):
        GameAdStateBase._init_fields(self)
        self.adConfigurationP = adConfiguration
    

    def initViewArray(self, viewArray):
        pass
    

    def onStart(self, anyType):
        self.init()
    

    def init(self):
        pass
    

    def isShowingAtLocation(self, location):
        return False
    

    def isShowingAt(self):
        return False
    

    def show(self):
        pass
    

    def hide(self):
        pass
    

    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    def processAdState(self, gameState, gameType):
        from ab.org.allbinary.game.GameType import GameType
        from ab.org.allbinary.game.state.GameState import GameState
        pass
    

    def processPageAdState(self):
        pass
    

    # throws Exception
    def playingAdState(self):
        pass
    

    # throws Exception
    def playingAdStateWH(self, width, height):
        pass
    

    # throws Exception
    def notPlayingAdState(self):
        pass
    

    def setGameIsReady(self, gameIsReady):
        pass
    

    def isGameIsReady(self):
        return False
    

    def getAdvertisements(self):
        return self.advertisementsP
    

    def getAdConfiguration(self):
        return self.adConfigurationP
    

    def isOkayToShowPageAd(self):
        return False
    

    def setOkayToShowAds(self, okayToShowAds):
        self.okayToShowAdsP = okayToShowAds
    

    def isOkayToShowAds(self):
        return self.okayToShowAdsP
    

    def isEnabled(self):
        return False
# from org.allbinary.game.GameType import GameType
# from org.allbinary.game.state.GameState import GameState
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
from ab.org.allbinary.business.advertisement.Advertisements import Advertisements


