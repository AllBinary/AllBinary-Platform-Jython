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
# package org.allbinary.game.score

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.score.HighScoresBase import HighScoresBase


@java_inherited_overloads
class BasicHighScoresFactory(HighScoresBase):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("abeClientInformation", None)
        vars(self).setdefault("softwareInformation", None)
        vars(self).setdefault("highScoresArray", None)
        vars(self).setdefault("TOP", None)
        vars(self).setdefault("SCORES", None)
        vars(self).setdefault("PERSONAL_HIGH_SCORES", None)
        vars(self).setdefault("WORLD_TOP_SCORES", None)
        vars(self).setdefault("FETCH", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "abeClientInformation" not in vars(self): self.abeClientInformation = None
        if "softwareInformation" not in vars(self): self.softwareInformation = None
        self.highScoresArray = [None] * (2)
        self.TOP = "Top"
        self.SCORES = "Scores"
        self.PERSONAL_HIGH_SCORES = "Personal Top Scores"
        self.WORLD_TOP_SCORES = "World Top Scores"
        self.FETCH = "fetchHighScores"
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", softwareInformation="SoftwareInformation")
    def __init__(self, abeClientInformation, softwareInformation):
        BasicHighScoresFactory._java_defaults(self)
        from ab.org.allbinary.logic.system.SoftwareInformation import SoftwareInformation
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        super(BasicHighScoresFactory, self).__init__()
        BasicHighScoresFactory._init_fields(self)
        self.abeClientInformation = abeClientInformation
        self.softwareInformation = softwareInformation
    

    @java_hints(gameInfo="GameInfo", highScoresResultsListener="HighScoresResultsListener")
    def fetchHighScores(self, gameInfo, highScoresResultsListener):
        from ab.org.allbinary.game.GameInfo import GameInfo
        self.logUtil.putF("Getting Remote/Local HighScores", self, self.FETCH)
        self.fetchHighScoresPreload(gameInfo, highScoresResultsListener, True)
    

    @java_hints(gameInfo="GameInfo", highScoresResultsListener="HighScoresResultsListener", preload="bool")
    def fetchHighScoresPreload(self, gameInfo, highScoresResultsListener, preload):
        from ab.org.allbinary.game.score.RecordStoreHighScores import RecordStoreHighScores
        from ab.org.allbinary.game.score.ScoreComparator import ScoreComparator
        from ab.org.allbinary.game.score.LastFetchHighScoresFactory import LastFetchHighScoresFactory
        from ab.org.allbinary.thread.ARunnable import ARunnable
        from ab.org.allbinary.game.BasicHighScoresGameInfoFactory import BasicHighScoresGameInfoFactory
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.GameType import GameType
        from ab.org.allbinary.game.GameTypeFactory import GameTypeFactory
        from ab.org.allbinary.game.score.remote.RemoteHighScores import RemoteHighScores
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.thread.SecondaryThreadPool import SecondaryThreadPool
        _java_listener_owner = self
        class _JavaListenerN66612(ARunnable):
            
            

            def run(self):
                from ab.org.allbinary.game.score.RecordStoreHighScores import RecordStoreHighScores
                from ab.org.allbinary.game.score.ScoreComparator import ScoreComparator
                from ab.org.allbinary.game.score.LastFetchHighScoresFactory import LastFetchHighScoresFactory
                from ab.org.allbinary.game.BasicHighScoresGameInfoFactory import BasicHighScoresGameInfoFactory
                from ab.org.allbinary.game.GameInfo import GameInfo
                from ab.org.allbinary.game.GameType import GameType
                from ab.org.allbinary.game.GameTypeFactory import GameTypeFactory
                from ab.org.allbinary.game.score.remote.RemoteHighScores import RemoteHighScores
                from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
                from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
                logUtil = LogUtil.getInstance()
                try:
                    logUtil.putF(_java_listener_owner.commonStrings.START, self, _java_listener_owner.FETCH)
                    _java_listener_owner.highScoresArray.__setitem__(0, RecordStoreHighScores.getInstance(_java_listener_owner.abeClientInformation, gameInfo, _java_listener_owner.TOP, _java_listener_owner.PERSONAL_HIGH_SCORES, _java_listener_owner.SCORES, ScoreComparator(True)))
                    gameType = gameInfo.getGameType()
                    gameTypeFactory = GameTypeFactory.getInstance()
                    gameInfo2 = gameInfo
                    if gameType is gameTypeFactory.SINGLE_PLAYER or gameType is gameTypeFactory.BOT:
                        gameInfo2 = BasicHighScoresGameInfoFactory.getInstance().SINGLE_PLAYER_SERVER
                    elif gameType is gameTypeFactory.MULTI_PLAYER:
                        gameInfo2 = BasicHighScoresGameInfoFactory.getInstance().MULTI_PLAYER_SERVER
                    _java_listener_owner.highScoresArray.__setitem__(1, RemoteHighScores.getInstancePreload(_java_listener_owner.abeClientInformation, _java_listener_owner.softwareInformation, gameInfo2, _java_listener_owner.WORLD_TOP_SCORES, _java_listener_owner.SCORES, BooleanFactory.getInstance().FALSE, preload))
                    logUtil.putF(_java_listener_owner.commonStrings.END, self, _java_listener_owner.FETCH)
                    LastFetchHighScoresFactory.getInstance().highScoresArray = _java_listener_owner.highScoresArray
                    highScoresResultsListener.setHighScoresArray(_java_listener_owner.highScoresArray)
                except Exception as e:
                    logUtil.put((self if hasattr(self, "commonStrings") else _java_listener_owner).commonStrings.EXCEPTION, self, _java_listener_owner.FETCH, e)
        SecondaryThreadPool.getInstance().runTask(_JavaListenerN66612()
            )
    

    def createHighScoresHelper(self):
        from ab.org.allbinary.game.score.HighScoresHelper2 import HighScoresHelper2
        return HighScoresHelper2()
    

    @staticmethod
    @java_hints(index2="int")
    def loaded(index2):
        if index2 >= 0:
            return True
        return False
# from org.allbinary.thread.ARunnable import ARunnable
# from org.allbinary.game.BasicHighScoresGameInfoFactory import BasicHighScoresGameInfoFactory
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.game.GameType import GameType
# from org.allbinary.game.GameTypeFactory import GameTypeFactory
# from org.allbinary.game.score.remote.RemoteHighScores import RemoteHighScores
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.system.SoftwareInformation import SoftwareInformation
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.thread.SecondaryThreadPool import SecondaryThreadPool


