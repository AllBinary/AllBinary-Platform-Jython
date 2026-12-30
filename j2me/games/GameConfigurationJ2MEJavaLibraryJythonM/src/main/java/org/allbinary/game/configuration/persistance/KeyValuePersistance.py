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
# package org.allbinary.game.configuration.persistance

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.configuration.persistance.BasicPersitance import BasicPersitance


@java_inherited_overloads
class KeyValuePersistance(BasicPersitance):
    def _java_defaults(self):
        vars(self).setdefault("tsUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        self.tsUtil = TsUtil.getInstance()
    

    @java_hints(recordId="str")
    def __init__(self, recordId):
        KeyValuePersistance._java_defaults(self)
        super(KeyValuePersistance, self).__init__(recordId)
        KeyValuePersistance._init_fields(self)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def loadAll(self, abeClientInformation):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        self.loadAllSize(abeClientInformation, 1)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", size="int")
    def loadAllSize(self, abeClientInformation, size):
        from ab.org.allbinary.game.configuration.persistance.NullRecordStore import NullRecordStore
        from ab.org.allbinary.game.configuration.persistance.NullRecordFilter import NullRecordFilter
        from ab.org.allbinary.game.configuration.persistance.NullRecordComparator import NullRecordComparator
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.DataInputStream import DataInputStream
        from ab.javax.microedition.rms.RecordEnumeration import RecordEnumeration
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        recordStore = NullRecordStore.NULL_RECORD_STORE
        try:
            recordStore = RecordStore.openRecordStore(self.getRecordId(abeClientInformation), True)
            recordEnum = recordStore.enumerateRecords(NullRecordFilter.NULL_RECORD_FILTER, NullRecordComparator.NULL_RECORD_COMPARATOR, True)
            hashtable = None
            name = None
            value = None
            smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
            stringBuffer = StringMaker()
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
                    hashtable = ABHashtable()
                    for index in range(0, size):
                        name = inputStream.readUTF()
                        inputStream.readUTF()
                        value = inputStream.readUTF()
                        hashtable.put(name, value)
                    self.valueList.add(hashtable)
                    self.idList.add(smallIntegerSingletonFactory.getAt(id))
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            raise e
        finally:
            if recordStore is not None:
                PreLogUtil.put(self.persistanceStrings.CLOSING_RECORDSTORE, self, self.persistanceStrings.LOAD_ALL)
                recordStore.closeRecordStore()
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", hashtable="ABHashtable[object, object]")
    def save(self, abeClientInformation, hashtable):
        from ab.org.allbinary.game.configuration.persistance.NullRecordStore import NullRecordStore
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.DataOutputStream import DataOutputStream
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.HashtableUtil import HashtableUtil
        recordStore = NullRecordStore.NULL_RECORD_STORE
        try:
            self.logUtil.putF(unicode(StringMaker().append(self.persistanceStrings.SAVING).append(StringUtil.getInstance().toString(hashtable))), self, self.commonStrings.SAVE)
            recordStore = RecordStore.openRecordStore(self.getRecordId(abeClientInformation), True)
            byteArrayOutputStream = ByteArrayOutputStream()
            outputStream = DataOutputStream(byteArrayOutputStream)
            value = None
            commonSeps = CommonSeps.getInstance()
            objectArray = HashtableUtil.getInstance().getKeysAsArray(hashtable)
            anyType = None
            size = len(objectArray)
            for index in range(0, size):
                outputStream.writeUTF(objectArray[index])
                outputStream.writeUTF(commonSeps.EQUALS)
                anyType = objectArray[index]
                value = hashtable.get(anyType)
                outputStream.writeUTF(value)
            tsUtil = TsUtil.getInstance()
            savedGameBytes = tsUtil.getByteArray(unicode(byteArrayOutputStream))
            recordStore.addRecord(savedGameBytes, 0, len(savedGameBytes))
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            raise e
        finally:
            if recordStore is not None:
                PreLogUtil.put(self.persistanceStrings.CLOSING_RECORDSTORE, self, self.commonStrings.SAVE)
                recordStore.closeRecordStore()
    

    @java_hints(index="int")
    def get(self, index):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        hashtable = self.valueList.objectArray[index]
        return hashtable
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.DataInputStream import DataInputStream
# from java.io.DataOutputStream import DataOutputStream
# from javax.microedition.rms.RecordEnumeration import RecordEnumeration
# from javax.microedition.rms.RecordStore import RecordStore
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.HashtableUtil import HashtableUtil


