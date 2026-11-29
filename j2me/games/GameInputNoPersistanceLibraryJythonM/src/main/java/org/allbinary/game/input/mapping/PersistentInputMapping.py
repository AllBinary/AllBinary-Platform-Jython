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
# package org.allbinary.game.input.mapping

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


#GameInputNoPersistanceLibrary
class PersistentInputMapping(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.input.mapping.event.InputMappingEvent import InputMappingEvent
        from ab.org.allbinary.game.input.mapping.event.NullInputMappingEventListener import NullInputMappingEventListener
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.EnumerationUtil import EnumerationUtil
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.enumerationUtil = EnumerationUtil.getInstance()
        self.inputMapping = InputToGameKeyMapping()
        self.inputMappingEventListenerInterface = NullInputMappingEventListener.NULL_INPUT_MAPPING_EVENT_LISTENER
        if "inputPersistance" not in vars(self): self.inputPersistance = None
        self.inputMappingEvent = InputMappingEvent(self)
    

    @staticmethod
    def getNullInstance():
        from ab.org.allbinary.game.configuration.persistance.GamePersistanceStrings import GamePersistanceStrings
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if PersistentInputMapping.instance == NullUtil.getInstance().NULL_OBJECT:
            PersistentInputMapping.instance = PersistentInputMapping(GamePersistanceStrings.getInstance().SAVED_INPUT_CONFIGURATION_RECORD_ID)
        return PersistentInputMapping.instance
    

    def __init__(self, name):
        from ab.org.allbinary.game.input.InputPersistance import InputPersistance
        PersistentInputMapping._init_fields(self)
        self.inputPersistance = InputPersistance(name)
    

    def getTotalMapped(self):
        return self.getInputMapping().getHashtable().size()
    

    def isDefaultNew(self):
        return False
    

    def getDefault(self):
        from ab.org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
        return InputToGameKeyMapping.getNullInstance()
    

    # throws Exception
    def setDefault(self, abeClientInformation):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        self.getInputMapping().removeAll()
        self.getInputMapping().addMapping(self.getDefault())
        self.save(abeClientInformation)
    

    # throws Exception
    def update(self, abeClientInformation):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        self.inputPersistance.deleteAll(abeClientInformation)
        self.save(abeClientInformation)
    

    # throws Exception
    def save(self, abeClientInformation):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        self.inputPersistance.save(abeClientInformation, self.getInputMapping().getHashtable())
        self.inputMappingEvent.setInputToGameKeyMapping(self.getInputMapping())
        if self.getInputMappingEventListenerInterface() is not None:
            self.getInputMappingEventListenerInterface().onInputMappingEvent(self.inputMappingEvent)
    

    # throws Exception
    def init(self, abeClientInformation):
        from ab.java.util.Enumeration import Enumeration
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.INIT)
        try:
            self.inputPersistance.loadAll(abeClientInformation)
        except Exception as e:
            PreLogUtil.putOE(self.commonStrings.EXCEPTION, self, self.commonStrings.INIT, e)
            self.inputPersistance.deleteRecoreStore(abeClientInformation)
            self.setDefault(abeClientInformation)
            self.inputPersistance.loadAll(abeClientInformation)
        list_ = self.inputPersistance.getList()
        totalMappedTo = 0
        size = list_.size()
        hashtable = None
        enumeration = None
        mappedToInput = None
        gameActionInput = None
        for index in range(0, size):
            hashtable = list_.objectArray[index]
            enumeration = hashtable.keys()
            while self.enumerationUtil.hasMoreElements(enumeration):
                mappedToInput = self.enumerationUtil.nextElement(enumeration)
                gameActionInput = hashtable.get(mappedToInput)
                totalMappedTo += 1
                self.getInputMapping().add(gameActionInput, mappedToInput)
        stringBuffer = StringMaker()
        stringBuffer.append("End - Total Loaded Keys Mapped: ")
        stringBuffer.appendint(self.getTotalMapped())
        stringBuffer.append(" to: ")
        stringBuffer.appendint(totalMappedTo)
        self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.INIT)
    

    def setInputMappingEventListenerInterface(self, inputMappingEventListenerInterface):
        from ab.org.allbinary.game.input.mapping.event.InputMappingEventListenerInterface import InputMappingEventListenerInterface
        self.inputMappingEventListenerInterface = inputMappingEventListenerInterface
    

    def getInputMappingEventListenerInterface(self):
        from ab.org.allbinary.game.input.mapping.event.InputMappingEventListenerInterface import InputMappingEventListenerInterface
        return self.inputMappingEventListenerInterface
    

    def getInputMapping(self):
        return self.inputMapping
    

    # throws Exception
    def isDelete(self, input):
        from ab.org.allbinary.game.input.Input import Input
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
    

    # throws Exception
    def isSystemInput(self, input):
        from ab.org.allbinary.game.input.Input import Input
        raise Exception(self.commonStrings.NOT_IMPLEMENTED)
# from java.util.Enumeration import Enumeration
# from org.allbinary.game.configuration.persistance.GamePersistanceStrings import GamePersistanceStrings
# from org.allbinary.game.input.Input import Input
# from org.allbinary.game.input.InputPersistance import InputPersistance
# from org.allbinary.game.input.mapping.event.InputMappingEvent import InputMappingEvent
# from org.allbinary.game.input.mapping.event.InputMappingEventListenerInterface import InputMappingEventListenerInterface
# from org.allbinary.game.input.mapping.event.NullInputMappingEventListener import NullInputMappingEventListener
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.EnumerationUtil import EnumerationUtil
# from org.allbinary.util.ABHashtable import ABHashtable
from ab.org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping


def _PersistentInputMapping_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(PersistentInputMapping, "instance", _PersistentInputMapping_instance)

