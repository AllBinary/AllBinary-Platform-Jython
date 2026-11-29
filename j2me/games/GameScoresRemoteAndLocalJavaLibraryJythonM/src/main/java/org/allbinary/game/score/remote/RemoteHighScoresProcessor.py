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

from ab.java.lang.JavaRuntimeStatic import java_predicate
import threading
from ab.org.allbinary.game.score.remote.RemoteHighScoresProcessorInterface import RemoteHighScoresProcessorInterface


class RemoteHighScoresProcessor(RemoteHighScoresProcessorInterface):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.security.crypt.jcehelper.NoCrypt import NoCrypt
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.noCrypt = NoCrypt()
    

    def __init__(self):
        RemoteHighScoresProcessor._init_fields(self)
    

    # throws Exception
    def process(self, remoteHighScores, abeClientInformation, gameInfo):
        with self._lock:
            return RemoteHighScoresProcessor.__dict__["_process_unlocked"].__get__(self, RemoteHighScoresProcessor)(remoteHighScores, abeClientInformation, gameInfo)

    def _process_unlocked(self, remoteHighScores, abeClientInformation, gameInfo):
        from ab.org.allbinary.game.score.remote.RemoteHighScoresData import RemoteHighScoresData
        from ab.org.allbinary.game.score.remote.XmlRpcRemoteHighScoresClient import XmlRpcRemoteHighScoresClient
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.GameInfoData import GameInfoData
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.logic.communication.xmlrpc.XmlRpcAbeClient import XmlRpcAbeClient
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.HashtableUtil import HashtableUtil
        self.logUtil.putF("Begin Remote HighScores Retrieval", self, self.commonStrings.PROCESS)
        gameInfoData = GameInfoData.getInstance()
        hashtable = abeClientInformation.toHashtable()
        HashtableUtil.getInstance().putAll(gameInfo.toHashtable(), hashtable)
        hashtable.put(gameInfoData.SOFTWARE_INFORMATION, unicode(remoteHighScores.getSoftwareInformation()))
        hashtable.put(remoteHighScores.ASCENDING, unicode(remoteHighScores.getAscending()))
        displayInfoSingleton = DisplayInfoSingleton.getInstance()
        hashtable.put(displayInfoSingleton.ORIENTATION, BooleanFactory.getInstance().toStringb(java_predicate(displayInfoSingleton, "isPortrait")))
        hashtable.put(RemoteHighScoresData.getInstance().GAME_CONFIGURATION, unicode(GameConfigurationCentral.getInstance()))
        if XmlRpcAbeClient.isOnline:
            resultHashtable = XmlRpcRemoteHighScoresClient(abeClientInformation, "highscoresservicessl.php", "HighScoresService.process").get(hashtable, self.noCrypt)
            remoteHighScores.update(resultHashtable)
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.game.GameInfoData import GameInfoData
# from org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.xmlrpc.XmlRpcAbeClient import XmlRpcAbeClient
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.system.security.crypt.jcehelper.NoCrypt import NoCrypt
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.HashtableUtil import HashtableUtil


