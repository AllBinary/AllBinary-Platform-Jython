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
# package org.allbinary.game

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameInfo(object):
    NONE = None
    LEVEL_NAME = "LEVEL"

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.gameInfoData = GameInfoData.getInstance()
        if "gameType" not in vars(self): self.gameType = None
        if "gameMode" not in vars(self): self.gameMode = None
        if "playerType" not in vars(self): self.playerType = None
        if "highestLevel" not in vars(self): self.highestLevel = 0
        if "currentLevel" not in vars(self): self.currentLevel = 0
        self.NEW_LEVEL = "New Level: "
        self.SET_CURRENT_LEVEL = "setCurrentLevel"
        self.NEXT_GAME_LEVEL = "nextGameLevel"
    

    @java_hints(gameType="GameType", gameMode="GameMode", playerType="PlayerType", highestLevel="int", currentLevel="int")
    def __init__(self, gameType, gameMode, playerType, highestLevel, currentLevel):
        GameInfo._init_fields(self)
        self.gameType = gameType
        self.gameMode = gameMode
        self.setHighestLevel(highestLevel)
        self.currentLevel = currentLevel
        self.playerType = playerType
    

    def getGameType(self):
        return self.gameType
    

    def getGameMode(self):
        return self.gameMode
    

    def getPlayerType(self):
        return self.playerType
    

    def getHighestLevel(self):
        return self.highestLevel
    

    @java_hints(highestLevel="int")
    def setHighestLevel(self, highestLevel):
        self.highestLevel = highestLevel
    

    def getCurrentLevel(self):
        return self.currentLevel
    

    @java_hints(currentLevel="int")
    def setCurrentLevel(self, currentLevel):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.currentLevel = currentLevel
        self.logUtil.putF(unicode(StringMaker().append(self.NEW_LEVEL).appendint(self.getCurrentLevel())), self, self.SET_CURRENT_LEVEL)
    

    def nextGameLevel(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        if self.getCurrentLevel() < self.getHighestLevel():
            self.currentLevel = self.currentLevel + 1 if self.currentLevel != 2147483647 else -2147483648
        self.logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().NEXT).append(CommonSeps.getInstance().SPACE).append(self.NEW_LEVEL).appendint(self.getCurrentLevel())), self, self.NEXT_GAME_LEVEL)
    

    def previousGameLevel(self):
        if self.getCurrentLevel() > 1:
            self.currentLevel = self.currentLevel - 1 if self.currentLevel != -2147483648 else 2147483647
    

    def isLastLevel(self):
        if self.getCurrentLevel() >= self.getHighestLevel():
            return True
        else:
            return False
    

    def toHashtable(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        hashtable = StdUtil.getInstance().createHashtable()
        hashtable.put(self.gameInfoData.GAME_TYPE, unicode(self.getGameType()))
        hashtable.put(self.gameInfoData.GAME_MODE, unicode(self.gameMode))
        hashtable.put(self.gameInfoData.PLAYER_TYPE, unicode(self.playerType))
        hashtable.put(self.gameInfoData.HIGHEST_LEVEL, java_str(self.getHighestLevel()))
        hashtable.put(self.gameInfoData.CURRENT_LEVEL, java_str(self.currentLevel))
        return hashtable
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        commonSeps = CommonSeps.getInstance()
        stringBuffer.append(self.gameInfoData.GAME_TYPE)
        stringBuffer.append(commonSeps.EQUALS)
        stringBuffer.append(unicode(self.getGameType()))
        stringBuffer.append(commonSeps.COMMA_SEP)
        stringBuffer.append(self.gameInfoData.GAME_MODE)
        stringBuffer.append(commonSeps.EQUALS)
        stringBuffer.append(unicode(self.gameMode))
        stringBuffer.append(commonSeps.COMMA_SEP)
        stringBuffer.append(self.gameInfoData.PLAYER_TYPE)
        stringBuffer.append(commonSeps.EQUALS)
        stringBuffer.append(StringUtil.getInstance().toString(self.playerType))
        stringBuffer.append(commonSeps.COMMA_SEP)
        stringBuffer.append(self.gameInfoData.HIGHEST_LEVEL)
        stringBuffer.append(commonSeps.EQUALS)
        stringBuffer.appendint(self.getHighestLevel())
        stringBuffer.append(commonSeps.COMMA_SEP)
        stringBuffer.append(self.gameInfoData.CURRENT_LEVEL)
        stringBuffer.append(commonSeps.EQUALS)
        stringBuffer.appendint(self.currentLevel)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.util.ABHashtable import ABHashtable
from ab.org.allbinary.game.GameInfoData import GameInfoData


def _GameInfo_NONE():
    from ab.org.allbinary.game.GameTypeFactory import GameTypeFactory
    from ab.org.allbinary.game.GameMode import GameMode
    from ab.org.allbinary.game.PlayerTypesFactory import PlayerTypesFactory
    return GameInfo(GameTypeFactory.getInstance().NONE, GameMode.NONE, PlayerTypesFactory.getInstance().PLAYER_TYPE_ONE, -1, -1)

lazy_static(GameInfo, "NONE", _GameInfo_NONE)

