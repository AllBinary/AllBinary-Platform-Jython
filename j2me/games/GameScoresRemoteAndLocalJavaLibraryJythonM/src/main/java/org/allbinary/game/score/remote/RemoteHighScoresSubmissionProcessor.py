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
# package org.allbinary.game.score.remote

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.org.allbinary.game.score.remote.RemoteHighScoresSubmissionProcessorInterface import RemoteHighScoresSubmissionProcessorInterface


class RemoteHighScoresSubmissionProcessor(RemoteHighScoresSubmissionProcessorInterface):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.security.crypt.jcehelper.NoCrypt import NoCrypt
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.noCrypt = NoCrypt()
    

    def __init__(self):
        RemoteHighScoresSubmissionProcessor._init_fields(self)
    

    @java_hints(remoteHighScores="RemoteHighScores", abeClientInformation="AbeClientInformationInterface", highScore="HighScore")
    def process(self, remoteHighScores, abeClientInformation, highScore):
        with self._lock:
            return RemoteHighScoresSubmissionProcessor.__dict__["_process_unlocked"].__get__(self, RemoteHighScoresSubmissionProcessor)(remoteHighScores, abeClientInformation, highScore)

    @java_hints(remoteHighScores="RemoteHighScores", abeClientInformation="AbeClientInformationInterface", highScore="HighScore")
    def _process_unlocked(self, remoteHighScores, abeClientInformation, highScore):
        from ab.org.allbinary.game.score.remote.RemoteHighScoresData import RemoteHighScoresData
        from ab.org.allbinary.game.score.remote.RemoteHighScoresData import RemoteHighScoresData
        from ab.org.allbinary.game.score.remote.RemoteHighScoresData import RemoteHighScoresData
        from ab.org.allbinary.game.score.remote.RemoteHighScoresData import RemoteHighScoresData
        from ab.org.allbinary.game.score.remote.XmlRpcRemoteHighScoresClient import XmlRpcRemoteHighScoresClient
        from ab.org.allbinary.game.GameInfoData import GameInfoData
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.org.allbinary.game.score.HighScore import HighScore
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.logic.communication.xmlrpc.XmlRpcAbeClient import XmlRpcAbeClient
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.HashtableUtil import HashtableUtil
        try:
            self.logUtil.putF("Begin Remote HighScores Submission", self, self.commonStrings.PROCESS)
            gameInfoData = GameInfoData.getInstance()
            hashtable = abeClientInformation.toHashtable()
            HashtableUtil.getInstance().putAll(highScore.getGameInfo().toHashtable(), hashtable)
            hashtable.put(RemoteHighScoresData.getInstance().CUSTOMER_USER_NAME, "None")
            hashtable.put(RemoteHighScoresData.getInstance().DISPLAY_NAME, highScore.getName())
            hashtable.put(gameInfoData.SOFTWARE_INFORMATION, unicode(remoteHighScores.getSoftwareInformation()))
            hashtable.put(remoteHighScores.ASCENDING, unicode(remoteHighScores.getAscending()))
            displayInfoSingleton = DisplayInfoSingleton.getInstance()
            hashtable.put(displayInfoSingleton.ORIENTATION, BooleanFactory.getInstance().toStringb(java_predicate(displayInfoSingleton, "isPortrait")))
            hashtable.put(RemoteHighScoresData.getInstance().GAME_CONFIGURATION, unicode(GameConfigurationCentral.getInstance()))
            hashtable.put(RemoteHighScoresData.getInstance().SCORE, unicode(highScore.getScore()))
            if XmlRpcAbeClient.isOnline:
                resultHashtable = XmlRpcRemoteHighScoresClient(abeClientInformation, "highscoresubmissionservicessl.php", "HighScoreSubmissionService.process").get(hashtable, self.noCrypt)
                remoteHighScores.update(resultHashtable)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.PROCESS, e)
# from org.allbinary.game.GameInfoData import GameInfoData
# from org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
# from org.allbinary.game.score.HighScore import HighScore
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.xmlrpc.XmlRpcAbeClient import XmlRpcAbeClient
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.system.security.crypt.jcehelper.NoCrypt import NoCrypt
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.HashtableUtil import HashtableUtil


