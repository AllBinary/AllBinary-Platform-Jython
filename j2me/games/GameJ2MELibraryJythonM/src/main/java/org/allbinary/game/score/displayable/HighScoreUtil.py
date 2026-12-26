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
# package org.allbinary.game.score.displayable

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.score.HighScoresResultsListener import HighScoresResultsListener


class HighScoreUtil(HighScoresResultsListener):
    SUBMIT_TEXTBOX_COMMAND = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "highScoresFactoryInterface" not in vars(self): self.highScoresFactoryInterface = None
        if "highScoresArray" not in vars(self): self.highScoresArray = None
        if "highScore" not in vars(self): self.highScore = None
        if "abeClientInformation" not in vars(self): self.abeClientInformation = None
        if "gameInfo" not in vars(self): self.gameInfo = None
        if "highScoresHelper" not in vars(self): self.highScoresHelper = None
        self.firstTime = True
    

    @java_hints(highScoresFactoryInterface="HighScoresFactoryInterface", highScoresHelper="HighScoresHelperBaseInterface", abeClientInformation="AbeClientInformationInterface", gameInfo="GameInfo", cmdListener="CommandListener", name="str", highScore="HighScore")
    def __init__(self, highScoresFactoryInterface, highScoresHelper, abeClientInformation, gameInfo, cmdListener, name, highScore):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.score.HighScore import HighScore
        from ab.org.allbinary.game.score.HighScoresFactoryInterface import HighScoresFactoryInterface
        from ab.org.allbinary.game.score.HighScoresHelperBaseInterface import HighScoresHelperBaseInterface
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        HighScoreUtil._init_fields(self)
        self.highScoresFactoryInterface = highScoresFactoryInterface
        self.highScoresHelper = highScoresHelper
        self.highScoresArray = self.highScoresHelper.getHighScoresArray()
        self.highScore = highScore
        self.abeClientInformation = abeClientInformation
        self.gameInfo = gameInfo
    

    @java_hints(highScoresArray="list[HighScores]")
    def setHighScoresArray(self, highScoresArray):
        from ab.org.allbinary.game.score.HighScores import HighScores
        self.highScoresArray = highScoresArray
        self.firstTime = False
        self.saveHighScore()
    

    @java_hints(name="str")
    def update(self, name):
        from ab.org.allbinary.game.score.HighScoreNamePersistanceSingleton import HighScoreNamePersistanceSingleton
        HighScoreNamePersistanceSingleton.getInstance().save(self.abeClientInformation, self.gameInfo, name)
        self.highScore.setName(name)
    

    def saveHighScore(self):
        from ab.org.allbinary.game.score.HighScores import HighScores
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil.putF(unicode(StringMaker().append(self.commonStrings.START).append(StringUtil.getInstance().toString(self.highScore))), self, "saveHighScore")
        size = len(self.highScoresArray)
        if self.firstTime and size == 0:
            self.logUtil.putF("Games canvas did not give us any HighScores", self, "saveHighScore")
            self.highScoresFactoryInterface.fetchHighScores(self.gameInfo, self)
            return
        highScores = None
        highScoresAsString = None
        for index in range(0, size):
            highScores = self.highScoresArray[index]
            highScores.addHighScore(self.highScore)
            highScoresAsString = unicode(highScores)
            self.logUtil.putF(unicode(StringMaker().append("Added/Adding Score: ").append(highScoresAsString)), self, "saveHighScore")
        self.highScoresHelper.setHighScoresArray(self.highScoresArray)
    

    @java_hints(myCanvas="MyCanvas")
    def submit(self, myCanvas):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        commandListener = myCanvas.getCustomCommandListener()
        commandListener.commandAction(HighScoreUtil.SUBMIT_TEXTBOX_COMMAND, myCanvas)
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.game.score.HighScore import HighScore
# from org.allbinary.game.score.HighScoreNamePersistanceSingleton import HighScoreNamePersistanceSingleton
# from org.allbinary.game.score.HighScores import HighScores
# from org.allbinary.game.score.HighScoresFactoryInterface import HighScoresFactoryInterface
# from org.allbinary.game.score.HighScoresHelperBaseInterface import HighScoresHelperBaseInterface
# from org.allbinary.graphics.displayable.MyCanvas import MyCanvas
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonStrings import CommonStrings


def _HighScoreUtil_SUBMIT_TEXTBOX_COMMAND():
    from ab.javax.microedition.lcdui.Command import Command
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return Command("Submit", StringUtil.getInstance().EMPTY_STRING, Command.SCREEN, 1)

lazy_static(HighScoreUtil, "SUBMIT_TEXTBOX_COMMAND", _HighScoreUtil_SUBMIT_TEXTBOX_COMMAND)

