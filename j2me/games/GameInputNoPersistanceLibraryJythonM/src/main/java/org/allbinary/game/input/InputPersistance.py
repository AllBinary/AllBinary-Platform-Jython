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
from ab.org.allbinary.game.configuration.persistance.BasicPersitance import BasicPersitance


#GameInputNoPersistanceLibrary
@java_inherited_overloads
class InputPersistance(BasicPersitance):
    def _java_defaults(self):
        vars(self).setdefault("hashtableUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.util.HashtableUtil import HashtableUtil
        self.hashtableUtil = HashtableUtil.getInstance()
    

    @java_hints(name="str")
    def __init__(self, name):
        InputPersistance._java_defaults(self)
        super(InputPersistance, self).__init__(name)
        InputPersistance._init_fields(self)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def loadAll(self, abeClientInformation):
        from ab.javax.microedition.rms.RecordEnumeration import RecordEnumeration
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.org.allbinary.game.configuration.persistance.NullRecordComparator import NullRecordComparator
        from ab.org.allbinary.game.configuration.persistance.NullRecordFilter import NullRecordFilter
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        recordStore = RecordStore.openRecordStore(self.getRecordId(abeClientInformation), True)
        recordEnum = recordStore.enumerateRecords(NullRecordFilter.NULL_RECORD_FILTER, NullRecordComparator.NULL_RECORD_COMPARATOR, True)
        hashtable = None
        stringBuffer = StringMaker()
        smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        id = 0
        while java_predicate(recordEnum, "hasNextElement"):
            id = recordEnum.nextRecordId()
            stringBuffer.delete(0, stringBuffer.length())
            self.logUtil.putF(unicode(stringBuffer.append(self.persistanceStrings.LOADING_ID).appendint(id)), self, self.persistanceStrings.LOAD_ALL)
            hashtable = StdUtil.getInstance().createHashtable()
            self.valueList.add(hashtable)
            self.idList.add(smallIntegerSingletonFactory.getAt(id))
        recordStore.closeRecordStore()
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface", hashtable="ABHashtable[object, object]")
    def save(self, abeClientInformation, hashtable):
        from ab.javax.microedition.rms.RecordStore import RecordStore
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        PreLogUtil.put(unicode(StringMaker().append(self.persistanceStrings.NOT_SAVING).append(StringUtil.getInstance().toString(hashtable))), self, self.commonStrings.SAVE)
        recordStore = RecordStore.openRecordStore(self.getRecordId(abeClientInformation), True)
        gameActionInput = None
        list_ = None
        input = None
        inputObjectArray = self.hashtableUtil.getKeysAsArray(hashtable)
        size = len(inputObjectArray)
        for index in range(0, size):
            gameActionInput = inputObjectArray[index]
            list_ = hashtable.get(inputObjectArray[index])
            for index2 in range(0, list_.size()):
                input = list_.get(index2)
        recordStore.closeRecordStore()
# from javax.microedition.rms.RecordEnumeration import RecordEnumeration
# from javax.microedition.rms.RecordStore import RecordStore
# from org.allbinary.game.configuration.persistance.NullRecordComparator import NullRecordComparator
# from org.allbinary.game.configuration.persistance.NullRecordFilter import NullRecordFilter
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.HashtableUtil import HashtableUtil
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable


