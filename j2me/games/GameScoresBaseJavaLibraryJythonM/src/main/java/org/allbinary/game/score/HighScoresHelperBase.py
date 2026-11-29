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
# package org.allbinary.game.score

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.game.score.HighScoresHelperBaseInterface import HighScoresHelperBaseInterface


class HighScoresHelperBase(HighScoresHelperBaseInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.highScoresArrayP = LastFetchHighScoresFactory.getInstance().highScoresArray

    def __init__(self):
        HighScoresHelperBase._init_fields(self)
    

    def setHighScoresArray(self, highScoresArrayP):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        if highScoresArrayP is not None:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.putF(unicode(StringMaker().append(commonStrings.START).appendint(len(highScoresArrayP))), self, "setHighScoresArray")
        else:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.putF(commonStrings.START, self, "setHighScoresArray")
        self.highScoresArrayP = highScoresArrayP
    

    def getNextHighScores(self):
        from ab.org.allbinary.game.score.NullHighScoresSingletonFactory import NullHighScoresSingletonFactory
        return NullHighScoresSingletonFactory.getInstance()
    

    def isAnyHighScores(self):
        raise RuntimeError()
    

    def setSelectedHighScores(self, selectedHighScores):
        pass
    

    def getSelectedHighScores(self):
        from ab.org.allbinary.game.score.NullHighScoresSingletonFactory import NullHighScoresSingletonFactory
        return NullHighScoresSingletonFactory.getInstance()
    

    def getHighScoresArray(self):
        return self.highScoresArrayP
    

    def selectHighScores(self):
        pass
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.game.score.LastFetchHighScoresFactory import LastFetchHighScoresFactory


