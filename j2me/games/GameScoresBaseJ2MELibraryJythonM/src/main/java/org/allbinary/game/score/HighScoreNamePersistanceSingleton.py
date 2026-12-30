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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class HighScoreNamePersistanceSingleton(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.persistance.PlatformRecordIdUtil import PlatformRecordIdUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil = LogUtil.getInstance()
        self.tsUtil = TsUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.platformRecordIdUtil = PlatformRecordIdUtil.getInstance()
        self.RECORD_ID = "_SN"
        self.name = StringUtil.getInstance().EMPTY_STRING
        self.nameBasicArrayList = BasicArrayListD()

    def __init__(self):
        HighScoreNamePersistanceSingleton._init_fields(self)
    

    @staticmethod
    def getInstance():
        return HighScoreNamePersistanceSingleton.SINGLETON
    

    def clear(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.name = StringUtil.getInstance().EMPTY_STRING
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", gameInfo="GameInfo")
    def deleteAll(self, abeClientInformation, gameInfo):
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        size = self.nameBasicArrayList.size()
        for index in range(0, size):
            integer = self.nameBasicArrayList.objectArray[index]
            self.delete(abeClientInformation, gameInfo, int(integer))
        self.clear()
    

    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def getRecordId(self, abeClientInformation):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        return self.platformRecordIdUtil.getRecordId(abeClientInformation, self.RECORD_ID)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", gameInfo="GameInfo", deleteId="int")
    def delete(self, abeClientInformation, gameInfo, deleteId):
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.configuration.persistance.NullRecordStore import NullRecordStore
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        recordStore = NullRecordStore.NULL_RECORD_STORE
        try:
            self.logUtil.putF(unicode(StringMaker().append("Deleting: ").appendint(deleteId)), self, self.commonStrings.delete)
            recordStore = RecordStore.openRecordStore(self.getRecordId(abeClientInformation), True)
            recordStore.deleteRecord(deleteId)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            raise e
        finally:
            if recordStore is not None:
                PreLogUtil.put("Closing RecordStore", self, self.commonStrings.delete)
                recordStore.closeRecordStore()
    

    def getIds(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.nameBasicArrayList
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", gameInfo="GameInfo")
    def load(self, abeClientInformation, gameInfo):
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.DataInputStream import DataInputStream
        from ab.javax.microedition.rms.RecordEnumeration import RecordEnumeration
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.javax.microedition.rms.RecordStoreException import RecordStoreException
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.configuration.persistance.NullRecordComparator import NullRecordComparator
        from ab.org.allbinary.game.configuration.persistance.NullRecordFilter import NullRecordFilter
        from ab.org.allbinary.game.configuration.persistance.NullRecordStore import NullRecordStore
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.java.exception.ExceptionUtil import ExceptionUtil
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        recordStore = NullRecordStore.NULL_RECORD_STORE
        try:
            if self.name == StringUtil.getInstance().EMPTY_STRING:
                LOADING_ID = "Loading id: "
                recordStore = RecordStore.openRecordStore(self.getRecordId(abeClientInformation), True)
                recordEnum = recordStore.enumerateRecords(NullRecordFilter.NULL_RECORD_FILTER, NullRecordComparator.NULL_RECORD_COMPARATOR, True)
                smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
                recordAsBytes = None
                byteArrayInputStream = None
                inputStream = None
                while java_predicate(recordEnum, "hasNextElement"):
                    id = recordEnum.nextRecordId()
                    self.logUtil.putF(unicode(StringMaker().append(LOADING_ID).appendint(id)), self, self.commonStrings.LOAD)
                    recordAsBytes = self.tsUtil.getRecord(recordStore, id)
                    byteArrayInputStream = ByteArrayInputStream(recordAsBytes)
                    inputStream = DataInputStream(byteArrayInputStream)
                    while inputStream.available() > 0:
                        self.name = inputStream.readUTF()
                    self.nameBasicArrayList.add(smallIntegerSingletonFactory.getAt(id))
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.save(abeClientInformation, gameInfo, self.name)
            self.logUtil.putF(unicode(StringMaker().append(self.commonStrings.EXCEPTION_LABEL).append(ExceptionUtil.getInstance().getStackTrace(e))), self, self.commonStrings.LOAD)
        finally:
            try:
                if recordStore is not None:
                    PreLogUtil.put("Closing RecordStore", self, self.commonStrings.LOAD)
                    recordStore.closeRecordStore()
            except RecordStoreException as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.LOAD, e)
        return self.name
    

    @java_hints(abeClientInformation="AbeClientInformationInterface", gameInfo="GameInfo", name="str")
    def save(self, abeClientInformation, gameInfo, name):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.DataOutputStream import DataOutputStream
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.javax.microedition.rms.RecordStoreException import RecordStoreException
        from ab.org.allbinary.game.GameInfo import GameInfo
        from ab.org.allbinary.game.configuration.persistance.NullRecordStore import NullRecordStore
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        recordStore = NullRecordStore.NULL_RECORD_STORE
        try:
            self.logUtil.putF(unicode(StringMaker().append("Saving: ").append(name)), self, self.commonStrings.SAVE)
            recordStore = RecordStore.openRecordStore(self.getRecordId(abeClientInformation), True)
            byteArrayOutputStream = ByteArrayOutputStream()
            outputStream = DataOutputStream(byteArrayOutputStream)
            outputStream.writeUTF(name)
            savedGameBytes = byteArrayOutputStream.toByteArray()
            recordStore.addRecord(savedGameBytes, 0, len(savedGameBytes))
            self.name = name
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.SAVE, e)
        finally:
            try:
                if recordStore is not None:
                    PreLogUtil.put("Closing RecordStore", self, self.commonStrings.SAVE)
                    recordStore.closeRecordStore()
            except RecordStoreException as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.SAVE, e)
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.DataInputStream import DataInputStream
# from java.io.DataOutputStream import DataOutputStream
# from javax.microedition.rms.RecordEnumeration import RecordEnumeration
# from javax.microedition.rms.RecordStore import RecordStore
# from javax.microedition.rms.RecordStoreException import RecordStoreException
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.game.GameInfo import GameInfo
# from org.allbinary.game.configuration.persistance.NullRecordComparator import NullRecordComparator
# from org.allbinary.game.configuration.persistance.NullRecordFilter import NullRecordFilter
# from org.allbinary.game.configuration.persistance.NullRecordStore import NullRecordStore
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.java.exception.ExceptionUtil import ExceptionUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.persistance.PlatformRecordIdUtil import PlatformRecordIdUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _HighScoreNamePersistanceSingleton_SINGLETON():
    return HighScoreNamePersistanceSingleton()

lazy_static(HighScoreNamePersistanceSingleton, "SINGLETON", _HighScoreNamePersistanceSingleton_SINGLETON)

