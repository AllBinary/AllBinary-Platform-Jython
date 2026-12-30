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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.game.configuration.persistance.BasicPersitance import BasicPersitance


#GameInputPersistanceLibrary
@java_inherited_overloads
class InputPersistance(BasicPersitance):
    def _java_defaults(self):
        vars(self).setdefault("tsUtil", None)
        vars(self).setdefault("hashtableUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.util.HashtableUtil import HashtableUtil
        self.tsUtil = TsUtil.getInstance()
        self.hashtableUtil = HashtableUtil.getInstance()
    

    @java_hints(name="str")
    def __init__(self, name):
        InputPersistance._java_defaults(self)
        super(InputPersistance, self).__init__(name)
        InputPersistance._init_fields(self)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def loadAll(self, abeClientInformation):
        from ab.org.allbinary.game.input.GameKeyMappingFactory import GameKeyMappingFactory
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.DataInputStream import DataInputStream
        from ab.javax.microedition.rms.RecordEnumeration import RecordEnumeration
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.org.allbinary.game.configuration.persistance.NullRecordComparator import NullRecordComparator
        from ab.org.allbinary.game.configuration.persistance.NullRecordFilter import NullRecordFilter
        from ab.org.allbinary.game.configuration.persistance.NullRecordStore import NullRecordStore
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        recordStore = NullRecordStore.NULL_RECORD_STORE
        try:
            recordStore = RecordStore.openRecordStore(self.getRecordId(abeClientInformation), True)
            recordEnum = recordStore.enumerateRecords(NullRecordFilter.NULL_RECORD_FILTER, NullRecordComparator.NULL_RECORD_COMPARATOR, True)
            gameActionInputId = 0
            inputId = 0
            gameActionInput = None
            input = None
            hashtable = None
            gameKeyFactory = GameKeyMappingFactory.getInstance()
            stringBuffer = StringMaker()
            inputFactory = InputFactory.getInstance()
            smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
            stdUtil = StdUtil.getInstance()
            recordAsBytes = None
            byteArrayInputStream = None
            inputStream = None
            while java_predicate(recordEnum, "hasNextElement"):
                id = recordEnum.nextRecordId()
                stringBuffer.delete(0, stringBuffer.length())
                self.logUtil.putF(unicode(stringBuffer.append(self.persistanceStrings.LOADING_ID).appendint(id)), self, self.persistanceStrings.LOAD_ALL)
                recordAsBytes = self.tsUtil.getRecord(recordStore, id)
                if recordAsBytes is not None:
                    byteArrayInputStream = ByteArrayInputStream(recordAsBytes)
                    inputStream = DataInputStream(byteArrayInputStream)
                    hashtable = stdUtil.createHashtable()
                    value = 0
                    while inputStream.available() > 0:
                        gameActionInputIdAsString = inputStream.readUTF()
                        value = java_parse_int(gameActionInputIdAsString, 10)
                        gameActionInputId = value
                        inputStream.readUTF()
                        value = java_parse_int(inputStream.readUTF(), 10)
                        inputId = value
                        gameActionInput = gameKeyFactory.getGameKey((_jw if [_jw for _jw in (gameActionInputId,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                        input = inputFactory.getInstanceById((_jw if [_jw for _jw in (inputId,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                        if input is inputFactory.NO_INPUT or gameActionInput is None:
                            stringBuffer.delete(0, stringBuffer.length())
                            if input is inputFactory.NO_INPUT:
                                stringBuffer.append(self.persistanceStrings.ERROR_LOADING_ID)
                                stringBuffer.appendlong(inputId)
                                stringBuffer.append(self.persistanceStrings.GAME_ACTION_INPUT)
                                stringBuffer.appendlong(gameActionInputId)
                                PreLogUtil.put(unicode(stringBuffer), self, self.persistanceStrings.LOAD_ALL)
                            if gameActionInput is None:
                                stringBuffer.delete(0, stringBuffer.length())
                                stringBuffer.append(self.persistanceStrings.ERROR_LOADING)
                                stringBuffer.appendlong(gameActionInputId)
                                stringBuffer.append(self.persistanceStrings.ID)
                                stringBuffer.appendlong(inputId)
                                PreLogUtil.put(unicode(stringBuffer), self, self.persistanceStrings.LOAD_ALL)
                        else:
                            pass
                        hashtable.put(input, gameActionInput)
                    self.valueList.add(hashtable)
                    self.idList.add(smallIntegerSingletonFactory.getAt(id))
                else:
                    pass
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            raise e
        finally:
            if recordStore is not None:
                PreLogUtil.put(self.persistanceStrings.CLOSING_RECORDSTORE, self, self.persistanceStrings.LOAD_ALL)
                recordStore.closeRecordStore()
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", hashtable="ABHashtable[object, object]")
    def save(self, abeClientInformation, hashtable):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.DataOutputStream import DataOutputStream
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.org.allbinary.game.configuration.persistance.NullRecordStore import NullRecordStore
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        recordStore = NullRecordStore.NULL_RECORD_STORE
        try:
            stringBuffer = StringMaker()
            PreLogUtil.put(unicode(stringBuffer.append(self.persistanceStrings.SAVING).append(StringUtil.getInstance().toString(hashtable))), self, self.commonStrings.SAVE)
            recordStore = RecordStore.openRecordStore(self.getRecordId(abeClientInformation), True)
            byteArrayOutputStream = ByteArrayOutputStream()
            outputStream = DataOutputStream(byteArrayOutputStream)
            gameActionInput = None
            list_ = None
            input = None
            savedGameBytes = None
            commonSeps = CommonSeps.getInstance()
            smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
            inputObjectArray = self.hashtableUtil.getKeysAsArray(hashtable)
            size = len(inputObjectArray)
            for index in range(0, size):
                gameActionInput = inputObjectArray[index]
                list_ = hashtable.get(inputObjectArray[index])
                for index2 in range(0, list_.size()):
                    gameActionInputIdAsString = unicode(smallIntegerSingletonFactory.getAt(gameActionInput.getId()))
                    outputStream.writeUTF(gameActionInputIdAsString)
                    outputStream.writeUTF(commonSeps.EQUALS)
                    input = list_.objectArray[index2]
                    inputIdAsString = unicode(smallIntegerSingletonFactory.getAt(input.getId()))
                    outputStream.writeUTF(inputIdAsString)
            savedGameBytes = byteArrayOutputStream.toByteArray()
            recordStore.addRecord(savedGameBytes, 0, len(savedGameBytes))
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            raise e
        finally:
            if recordStore is not None:
                PreLogUtil.put(self.persistanceStrings.CLOSING_RECORDSTORE, self, self.commonStrings.SAVE)
                recordStore.closeRecordStore()
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.DataInputStream import DataInputStream
# from java.io.DataOutputStream import DataOutputStream
# from javax.microedition.rms.RecordEnumeration import RecordEnumeration
# from javax.microedition.rms.RecordStore import RecordStore
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.game.configuration.persistance.NullRecordComparator import NullRecordComparator
# from org.allbinary.game.configuration.persistance.NullRecordFilter import NullRecordFilter
# from org.allbinary.game.configuration.persistance.NullRecordStore import NullRecordStore
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.HashtableUtil import HashtableUtil
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable


