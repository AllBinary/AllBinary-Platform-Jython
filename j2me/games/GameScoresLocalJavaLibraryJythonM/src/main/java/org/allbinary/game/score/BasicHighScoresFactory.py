# -*- coding: utf-8 -*-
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
        vars(self).setdefault("highScoresArray", None)
        vars(self).setdefault("TOP", None)
        vars(self).setdefault("SCORES", None)
        vars(self).setdefault("PERSONAL_HIGH_SCORES", None)
        vars(self).setdefault("FETCH", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "abeClientInformation" not in vars(self): self.abeClientInformation = None
        self.highScoresArray = [None] * (1)
        self.TOP = "Top"
        self.SCORES = "Scores"
        self.PERSONAL_HIGH_SCORES = "Personal Top Scores"
        self.FETCH = "fetchHighScores"
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", softwareInformation="SoftwareInformation")
    def __init__(self, abeClientInformation, softwareInformation):
        BasicHighScoresFactory._java_defaults(self)
        from ab.org.allbinary.logic.system.SoftwareInformation import SoftwareInformation
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        super(BasicHighScoresFactory, self).__init__()
        BasicHighScoresFactory._init_fields(self)
        self.abeClientInformation = abeClientInformation
    

    @java_hints(gameInfo="GameInfo", highScoresResultsListener="HighScoresResultsListener")
    def fetchHighScores(self, gameInfo, highScoresResultsListener):
        from ab.org.allbinary.game.GameInfo import GameInfo
        self.logUtil.putF("Getting Local HighScores", self, self.FETCH)
        self.fetchHighScoresPreload(gameInfo, highScoresResultsListener, True)
    

    @java_hints(gameInfo="GameInfo", highScoresResultsListener="HighScoresResultsListener", preload="bool")
    def fetchHighScoresPreload(self, gameInfo, highScoresResultsListener, preload):
        from ab.org.allbinary.game.score.RecordStoreHighScores import RecordStoreHighScores
        from ab.org.allbinary.game.score.ScoreComparator import ScoreComparator
        from ab.org.allbinary.game.GameInfo import GameInfo
        try:
            self.highScoresArray.__setitem__(0, RecordStoreHighScores.getInstance(self.abeClientInformation, gameInfo, self.TOP, self.PERSONAL_HIGH_SCORES, self.SCORES, ScoreComparator(True)))
            highScoresResultsListener.setHighScoresArray(self.highScoresArray)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.FETCH, e)
    

    def createHighScoresHelper(self):
        from ab.org.allbinary.game.score.HighScoresHelper2 import HighScoresHelper2
        return HighScoresHelper2()
    

    @staticmethod
    @java_hints(index2="int")
    def loaded(index2):
        if index2 >= 0:
            return True
        return False
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.system.SoftwareInformation import SoftwareInformation
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface


