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

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.score.HighScores import HighScores


@java_inherited_overloads
class RecordStoreHighScores(HighScores):
    CLASS_LOCK_OBJECT = None
    hashTable = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("lockObject", None)
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("platformRecordIdUtil", None)
        vars(self).setdefault("tsUtil", None)
        vars(self).setdefault("RECORD_ID", None)
        vars(self).setdefault("MAXHIGHSCORES", 0)
        vars(self).setdefault("gameInfo", None)
        vars(self).setdefault("abeClientInformation", None)
        vars(self).setdefault("recordComparatorInterface", None)

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.persistance.PlatformRecordIdUtil import PlatformRecordIdUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.lockObject = SynchObject()
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.platformRecordIdUtil = PlatformRecordIdUtil.getInstance()
        self.tsUtil = TsUtil.getInstance()
        self.RECORD_ID = "_HS"
        self.MAXHIGHSCORES = 100
        if "gameInfo" not in vars(self): self.gameInfo = None
        if "abeClientInformation" not in vars(self): self.abeClientInformation = None
        if "recordComparatorInterface" not in vars(self): self.recordComparatorInterface = None
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", gameInfo="GameInfo", name="str", heading="str", columnTwoHeading="str", recordComparatorInterface="RecordComparator")
    def __init__(self, abeClientInformation, gameInfo, name, heading, columnTwoHeading, recordComparatorInterface):
        RecordStoreHighScores._java_defaults(self)
        from ab.javax.microedition.rms.RecordComparator import RecordComparator
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        super(RecordStoreHighScores, self).__init__(name, heading, columnTwoHeading)
        RecordStoreHighScores._init_fields(self)
        self.abeClientInformation = abeClientInformation
        self.gameInfo = gameInfo
        self.recordComparatorInterface = recordComparatorInterface
        self.load()
    

    @staticmethod
    @java_hints(abeClientInformation="AbeClientInformationInterface", gameInfo="GameInfo", highScoreName="str", heading="str", columnTwoHeading="str", recordComparatorInterface="RecordComparator")
    def getInstance(abeClientInformation, gameInfo, highScoreName, heading, columnTwoHeading, recordComparatorInterface):
        from ab.javax.microedition.rms.RecordComparator import RecordComparator
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        with java_monitor(RecordStoreHighScores.CLASS_LOCK_OBJECT):
            highScoresCanBeNull = RecordStoreHighScores.hashTable.get(highScoreName)
            if highScoresCanBeNull is None:
                highScores = RecordStoreHighScores(abeClientInformation, gameInfo, highScoreName, heading, columnTwoHeading, recordComparatorInterface)
                RecordStoreHighScores.hashTable.put(highScores.getName(), highScores)
                return highScores
            return highScoresCanBeNull
    

    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def getRecordId(self, abeClientInformation):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        return self.platformRecordIdUtil.getRecordId(abeClientInformation, unicode(StringMaker().append(CommonSeps.getInstance().UNDERSCORE).append(self.getName()).append(self.RECORD_ID)))
    

    @java_hints(newHighScore="HighScore")
    def addHighScore(self, newHighScore):
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.javax.microedition.rms.RecordStoreException import RecordStoreException
        from ab.org.allbinary.game.configuration.persistance.NullRecordStore import NullRecordStore
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        with java_monitor(self.lockObject):
            recordStore = NullRecordStore.NULL_RECORD_STORE
            try:
                self.logUtil.putF(unicode(StringMaker().append("Adding HighScore: ").appendlong(int(newHighScore.getScore()))), self, self.commonStrings.ADD)
                if java_predicate(self, "isTooManyHighScores"):
                    self.logUtil.putF("Removing Lowest Score", self, self.commonStrings.ADD)
                    self.removeLowestHighScore()
                recordStore = RecordStore.openRecordStore(self.getRecordId(self.abeClientInformation), True)
                highScoreBytes = newHighScore.getAsBytes()
                recordId = recordStore.addRecord(highScoreBytes, 0, len(highScoreBytes))
                self.load()
            except RecordStoreException as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.ADD, e)
            except OSError as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.ADD, e)
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.ADD, e)
            finally:
                try:
                    if recordStore is not None:
                        PreLogUtil.put("Closing RecordStore", self, self.commonStrings.ADD)
                        recordStore.closeRecordStore()
                except RecordStoreException as e:
                    self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.ADD, e)
    

    def removeLowestHighScore(self):
        from ab.org.allbinary.game.score.HighScore import HighScore
        from ab.org.allbinary.game.score.HighScore import HighScore
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.DataInputStream import DataInputStream
        from ab.javax.microedition.rms.RecordComparator import RecordComparator
        from ab.javax.microedition.rms.RecordEnumeration import RecordEnumeration
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.javax.microedition.rms.RecordStoreException import RecordStoreException
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.configuration.persistance.NullRecordComparator import NullRecordComparator
        from ab.org.allbinary.game.configuration.persistance.NullRecordFilter import NullRecordFilter
        from ab.org.allbinary.game.configuration.persistance.NullRecordStore import NullRecordStore
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        recordStore = NullRecordStore.NULL_RECORD_STORE
        try:
            recordStore = RecordStore.openRecordStore(self.getRecordId(self.abeClientInformation), True)
            recordEnum = recordStore.enumerateRecords(NullRecordFilter.NULL_RECORD_FILTER, NullRecordComparator.NULL_RECORD_COMPARATOR, True)
            scoreComparator = (self.recordComparatorInterface)
            bestHighScore = HighScore(-1, "none", GameInfo.NONE, scoreComparator.getBestScore())
            recordAsBytes = None
            byteArrayInputStream = None
            inputStream = None
            while java_predicate(recordEnum, "hasNextElement"):
                id = recordEnum.nextRecordId()
                recordAsBytes = self.tsUtil.getRecord(recordStore, id)
                if recordAsBytes is not None:
                    byteArrayInputStream = ByteArrayInputStream(recordAsBytes)
                    inputStream = DataInputStream(byteArrayInputStream)
                    name = inputStream.readUTF()
                    nextScore = inputStream.readLong()
                    nextCurrentHighScore = HighScore(id, name, GameInfo.NONE, nextScore)
                    if self.recordComparatorInterface.compare(nextCurrentHighScore.getAsBytes(), bestHighScore.getAsBytes()) == RecordComparator.FOLLOWS:
                        bestHighScore = nextCurrentHighScore
            if bestHighScore.getId() != -1:
                self.logUtil.putF(unicode(StringMaker().append("Removing Lowest HighScore: ").appendlong(int(bestHighScore.getScore()))), self, self.commonStrings.LOAD)
                recordStore.deleteRecord(bestHighScore.getId())
        except RecordStoreException as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "removeLowestHighScore", e)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "removeLowestHighScore", e)
        finally:
            try:
                if recordStore is not None:
                    PreLogUtil.put("Closing RecordStore", self, "removeLowestHighScore")
                    recordStore.closeRecordStore()
            except RecordStoreException as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "removeLowestHighScore", e)
    

    def load(self):
        from ab.org.allbinary.game.score.HighScore import HighScore
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.DataInputStream import DataInputStream
        from ab.javax.microedition.rms.RecordComparator import RecordComparator
        from ab.javax.microedition.rms.RecordEnumeration import RecordEnumeration
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.javax.microedition.rms.RecordStoreException import RecordStoreException
        from ab.javax.microedition.rms.RecordStoreNotFoundException import RecordStoreNotFoundException
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.configuration.persistance.NullRecordComparator import NullRecordComparator
        from ab.org.allbinary.game.configuration.persistance.NullRecordFilter import NullRecordFilter
        from ab.org.allbinary.game.configuration.persistance.NullRecordStore import NullRecordStore
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        recordStore = NullRecordStore.NULL_RECORD_STORE
        try:
            recordStore = RecordStore.openRecordStore(self.getRecordId(self.abeClientInformation), True)
            self.setList(BasicArrayListD())
            recordEnum = recordStore.enumerateRecords(NullRecordFilter.NULL_RECORD_FILTER, NullRecordComparator.NULL_RECORD_COMPARATOR, True)
            recordAsBytes = None
            byteArrayInputStream = None
            inputStream = None
            while java_predicate(recordEnum, "hasNextElement"):
                id = recordEnum.nextRecordId()
                recordAsBytes = self.tsUtil.getRecord(recordStore, id)
                if recordAsBytes is not None:
                    byteArrayInputStream = ByteArrayInputStream(recordAsBytes)
                    inputStream = DataInputStream(byteArrayInputStream)
                    try:
                        name = inputStream.readUTF()
                        score = inputStream.readLong()
                        newHighScore = HighScore(id, name, GameInfo.NONE, score)
                        list_ = self.getList()
                        size = list_.size()
                        lastIndex = size
                        for index in range(0, size):
                            highScore = list_.objectArray[index]
                            if self.recordComparatorInterface.compare(newHighScore.getAsBytes(), highScore.getAsBytes()) == RecordComparator.PRECEDES:
                                lastIndex = index
                                break
                        list_.addAt(lastIndex, newHighScore)
                    except EOFException as e:
                        self.logUtil.put("EOF", self, self.commonStrings.LOAD, e)
                        raise e
        except RecordStoreNotFoundException as e:
            self.logUtil.put("No High Scores", self, self.commonStrings.LOAD, e)
        except RecordStoreException as e:
            self.logUtil.put(self.commonStrings.UNKNOWN, self, self.commonStrings.LOAD, e)
        except OSError as e:
            self.logUtil.put(self.commonStrings.UNKNOWN, self, self.commonStrings.LOAD, e)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.UNKNOWN, self, self.commonStrings.LOAD, e)
        finally:
            try:
                if recordStore is not None:
                    PreLogUtil.put("Closing RecordStore", self, self.commonStrings.LOAD)
                    recordStore.closeRecordStore()
            except RecordStoreException as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.LOAD, e)
    

    def isTooManyHighScores(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if self.getList() is not None and self.getList().size() < self.MAXHIGHSCORES:
            return False
        else:
            self.logUtil.putF(unicode(StringMaker().append("HighScores RecordStore Max Reached: ").appendint(self.MAXHIGHSCORES)), self, "isTooManyHighScores")
            return True
    

    # throws Exception
    @java_hints(newHighScore="HighScore")
    def isBestScore(self, newHighScore):
        from ab.javax.microedition.rms.RecordComparator import RecordComparator
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        with java_monitor(self.lockObject):
            try:
                if not (java_predicate(self, "isTooManyHighScores")):
                    self.logUtil.putF("Slot Available for a High Score", self, "isBestScore")
                    return True
                else:
                    list_ = self.getList()
                    size = list_.size()
                    for index in range(0, size):
                        highScore = list_.objectArray[index]
                        if self.recordComparatorInterface.compare(newHighScore.getAsBytes(), highScore.getAsBytes()) == RecordComparator.FOLLOWS:
                            self.logUtil.putF("Obtained a High Score", self, "isBestScore")
                            return True
                self.logUtil.putF("Not a High Score", self, "isBestScore")
                return False
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.ADD, e)
                raise e
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringBuffer = StringMaker()
        stringBuffer.append(java_super_call(super(RecordStoreHighScores, self), "toString"))
        list_ = self.getList()
        size = list_.size()
        for index in range(0, size):
            highScore = list_.objectArray[index]
            stringBuffer.append(highScore.getScoreString())
            stringBuffer.append(CommonSeps.getInstance().COMMA_SEP)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from java.io.DataInputStream import DataInputStream
# from java.io.EOFException import EOFException
# from java.io.IOException import IOException
# from javax.microedition.rms.RecordComparator import RecordComparator
# from javax.microedition.rms.RecordEnumeration import RecordEnumeration
# from javax.microedition.rms.RecordStore import RecordStore
# from javax.microedition.rms.RecordStoreException import RecordStoreException
# from javax.microedition.rms.RecordStoreNotFoundException import RecordStoreNotFoundException
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.game.configuration.persistance.NullRecordComparator import NullRecordComparator
# from org.allbinary.game.configuration.persistance.NullRecordFilter import NullRecordFilter
# from org.allbinary.game.configuration.persistance.NullRecordStore import NullRecordStore
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.persistance.PlatformRecordIdUtil import PlatformRecordIdUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.SynchObject import SynchObject
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _RecordStoreHighScores_CLASS_LOCK_OBJECT():
    from ab.org.allbinary.thread.SynchObject import SynchObject
    return SynchObject()

lazy_static(RecordStoreHighScores, "CLASS_LOCK_OBJECT", _RecordStoreHighScores_CLASS_LOCK_OBJECT)

def _RecordStoreHighScores_hashTable():
    from ab.org.allbinary.logic.StdUtil import StdUtil
    from ab.org.allbinary.util.ABHashtable import ABHashtable
    return StdUtil.getInstance().createHashtable()

lazy_static(RecordStoreHighScores, "hashTable", _RecordStoreHighScores_hashTable)

