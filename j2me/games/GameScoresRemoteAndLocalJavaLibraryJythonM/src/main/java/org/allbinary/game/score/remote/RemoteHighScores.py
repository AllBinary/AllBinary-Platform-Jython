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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.score.HighScores import HighScores


@java_inherited_overloads
class RemoteHighScores(HighScores):
    hashTable = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("enumerationUtil", None)
        vars(self).setdefault("abeClientInformation", None)
        vars(self).setdefault("softwareInformation", None)
        vars(self).setdefault("ascending", None)
        vars(self).setdefault("ASCENDING", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.util.EnumerationUtil import EnumerationUtil
        self.logUtil = LogUtil.getInstance()
        self.enumerationUtil = EnumerationUtil.getInstance()
        if "abeClientInformation" not in vars(self): self.abeClientInformation = None
        if "softwareInformation" not in vars(self): self.softwareInformation = None
        if "ascending" not in vars(self): self.ascending = None
        self.ASCENDING = "ASCENDING"
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", softwareInformation="SoftwareInformation", gameInfo="GameInfo", heading="str", columnTwoHeading="str", ascending="bool", preload="bool")
    def __init__(self, abeClientInformation, softwareInformation, gameInfo, heading, columnTwoHeading, ascending, preload):
        RemoteHighScores._java_defaults(self)
        from ab.org.allbinary.game.score.remote.RemoteHighScoresProcessorFactory import RemoteHighScoresProcessorFactory
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.logic.system.SoftwareInformation import SoftwareInformation
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        super(RemoteHighScores, self).__init__(unicode(gameInfo), heading, columnTwoHeading)
        RemoteHighScores._init_fields(self)
        self.abeClientInformation = abeClientInformation
        self.softwareInformation = softwareInformation
        self.setAscending(ascending)
        if preload:
            RemoteHighScoresProcessorFactory.getInstance().process(self, self.abeClientInformation, gameInfo)
    

    @staticmethod
    @java_hints(abeClientInformation="AbeClientInformationInterface", softwareInformation="SoftwareInformation", gameInfo="GameInfo", heading="str", columnTwoHeading="str", isAscending="bool")
    def getInstance(abeClientInformation, softwareInformation, gameInfo, heading, columnTwoHeading, isAscending):
        with RemoteHighScores._lock:
            return RemoteHighScores._getInstance_unlocked(abeClientInformation, softwareInformation, gameInfo, heading, columnTwoHeading, isAscending)

    @staticmethod
    @java_hints(abeClientInformation="AbeClientInformationInterface", softwareInformation="SoftwareInformation", gameInfo="GameInfo", heading="str", columnTwoHeading="str", isAscending="bool")
    def _getInstance_unlocked(abeClientInformation, softwareInformation, gameInfo, heading, columnTwoHeading, isAscending):
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.logic.system.SoftwareInformation import SoftwareInformation
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        return RemoteHighScores.getInstancePreload(abeClientInformation, softwareInformation, gameInfo, heading, columnTwoHeading, isAscending, True)
    

    @staticmethod
    @java_hints(abeClientInformation="AbeClientInformationInterface", softwareInformation="SoftwareInformation", gameInfo="GameInfo", heading="str", columnTwoHeading="str", isAscending="bool", preload="bool")
    def getInstancePreload(abeClientInformation, softwareInformation, gameInfo, heading, columnTwoHeading, isAscending, preload):
        with RemoteHighScores._lock:
            return RemoteHighScores._getInstancePreload_unlocked(abeClientInformation, softwareInformation, gameInfo, heading, columnTwoHeading, isAscending, preload)

    @staticmethod
    @java_hints(abeClientInformation="AbeClientInformationInterface", softwareInformation="SoftwareInformation", gameInfo="GameInfo", heading="str", columnTwoHeading="str", isAscending="bool", preload="bool")
    def _getInstancePreload_unlocked(abeClientInformation, softwareInformation, gameInfo, heading, columnTwoHeading, isAscending, preload):
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.score.RemoteErrorHighScoresSingletonFactory import RemoteErrorHighScoresSingletonFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.system.SoftwareInformation import SoftwareInformation
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        logUtil = LogUtil.getInstance()
        try:
            highScores = RemoteHighScores.hashTable.get(gameInfo)
            if highScores is None:
                highScores = RemoteHighScores(abeClientInformation, softwareInformation, gameInfo, heading, columnTwoHeading, isAscending, preload)
                RemoteHighScores.hashTable.put(gameInfo, highScores)
            return highScores
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            logUtil.put(commonStrings.EXCEPTION, RemoteErrorHighScoresSingletonFactory.getInstance(), commonStrings.GET_INSTANCE, e)
            return RemoteErrorHighScoresSingletonFactory.getInstance()
    

    @java_hints(newHighScore="HighScore")
    def addHighScore(self, newHighScore):
        from ab.org.allbinary.game.score.remote.RemoteHighScoresSubmissionProcessorFactory import RemoteHighScoresSubmissionProcessorFactory
        from ab.org.allbinary.game.score.HighScore import HighScore
        RemoteHighScoresSubmissionProcessorFactory.getInstance().process(self, self.abeClientInformation, newHighScore)
    

    @java_hints(hashtable="ABHashtable[object, object]")
    def update(self, hashtable):
        from ab.org.allbinary.game.score.remote.RemoteHighScoresData import RemoteHighScoresData
        from ab.java.util.Enumeration import Enumeration
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.game.score.HighScore import HighScore
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.getList().clear()
        vector = hashtable.get(RemoteHighScoresData.getInstance().HIGH_SCORES)
        if vector is not None:
            size = vector.size()
            for index in range(0, size):
                highScoreVector = vector.get(index)
                displayName = highScoreVector.get(0)
                score = highScoreVector.get(1)
                longScore = java_parse_int(score, 10, 64)
                highScore = HighScore(-1, displayName, None, longScore)
                self.getList().add(highScore)
        else:
            NEXT_ELEMENT = unicode(StringMaker().append(CommonLabels.getInstance().NEXT).append("Element: "))
            commonStrings = CommonStrings.getInstance()
            enumeration = hashtable.elements()
            nextElement = None
            while self.enumerationUtil.hasMoreElements(enumeration):
                nextElement = self.enumerationUtil.nextElement(enumeration)
                self.logUtil.putF((NEXT_ELEMENT if NEXT_ELEMENT is not None else "null") + java_str(nextElement), self, commonStrings.PROCESS)
    

    @java_hints(ascending="bool")
    def setAscending(self, ascending):
        self.ascending = ascending
    

    def getAscending(self):
        return self.ascending
    

    def getSoftwareInformation(self):
        from ab.org.allbinary.logic.system.SoftwareInformation import SoftwareInformation
        return self.softwareInformation
# from java.util.Enumeration import Enumeration
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.game.score.HighScore import HighScore
# from org.allbinary.game.score.RemoteErrorHighScoresSingletonFactory import RemoteErrorHighScoresSingletonFactory
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.SoftwareInformation import SoftwareInformation
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.EnumerationUtil import EnumerationUtil


def _RemoteHighScores_hashTable():
    from ab.org.allbinary.logic.StdUtil import StdUtil
    from ab.org.allbinary.util.ABHashtable import ABHashtable
    return StdUtil.getInstance().createHashtable()

lazy_static(RemoteHighScores, "hashTable", _RemoteHighScores_hashTable)

