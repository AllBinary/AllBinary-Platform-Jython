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

from ab.java.lang.JavaRuntimeStatic import java_predicate


class EndGameInfo(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.NORMAL_GAME_OVER_WIN = "You Won"
        self.TEASER_DEMO_GAME_END_LAST_LEVEL = "End of Demo."
        self.TEASER_DEMO_GAME_END = "Demo Game Over."
        self.gameOverStr = StringUtil.getInstance().EMPTY_STRING
        self.winStr = self.gameOverStr

    def __init__(self):
        EndGameInfo._init_fields(self)
    

    def update(self, gameInfo, myCanvas):
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        if java_predicate(gameInfo, "isLastLevel"):
            self.setWinStr(self.TEASER_DEMO_GAME_END_LAST_LEVEL)
            self.setGameOverStr(self.TEASER_DEMO_GAME_END_LAST_LEVEL)
        else:
            self.setWinStr(self.NORMAL_GAME_OVER_WIN)
            self.setGameOverStr(self.TEASER_DEMO_GAME_END)
    

    def getGameOverStr(self):
        return self.gameOverStr
    

    def setGameOverStr(self, gameOverStr):
        self.gameOverStr = gameOverStr
    

    def getWinStr(self):
        return self.winStr
    

    def setWinStr(self, winStr):
        self.winStr = winStr
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.graphics.displayable.MyCanvas import MyCanvas
# from org.allbinary.logic.string.StringUtil import StringUtil


