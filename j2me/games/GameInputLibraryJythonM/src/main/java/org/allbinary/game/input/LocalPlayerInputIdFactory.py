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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LocalPlayerInputIdFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.MAX_NUMBER_OF_PLAYERS = 6
        self.MAX_FAST_DEVICEID = 65
        self.deviceIdToplayerId = [0] * (self.MAX_FAST_DEVICEID)
        self.playerIdToDeviceId = [0] * (self.MAX_NUMBER_OF_PLAYERS)
        self.playersInPlay = [False] * (self.MAX_NUMBER_OF_PLAYERS)
        self.totalDevicesMapped = 0
    

    def __init__(self):
        LocalPlayerInputIdFactory._init_fields(self)
        for index in range((_jw if [_jw for _jw in (len(self.deviceIdToplayerId) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            self.deviceIdToplayerId[index] = -1
    

    @staticmethod
    def getInstance():
        return LocalPlayerInputIdFactory.instance
    

    @java_hints(playerInputId="int")
    def getDeviceId(self, playerInputId):
        return self.playerIdToDeviceId[playerInputId]
    

    @java_hints(deviceId="int")
    def getPlayerForDevice(self, deviceId):
        from ab.org.allbinary.game.input.analog.AnalogLocationInputFactory import AnalogLocationInputFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        index = 0
        if deviceId < self.MAX_FAST_DEVICEID:
            playerInputId = self.deviceIdToplayerId[deviceId]
            if playerInputId != -1:
                return playerInputId
        else:
            for index in range((_jw if [_jw for _jw in (self.totalDevicesMapped - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                if self.playerIdToDeviceId[index] == deviceId:
                    return index
        index = self.totalDevicesMapped
        if deviceId < self.MAX_FAST_DEVICEID:
            self.deviceIdToplayerId[deviceId] = index
        else:
            self.logUtil.putF(unicode(StringMaker().append("Added DeviceId: ").appendint(deviceId).append(" beyond fast Id list")), self, "getPlayerForDevice")
        self.playerIdToDeviceId[index] = deviceId
        AnalogLocationInputFactory.getInstance().addPlayer(self.totalDevicesMapped)
        self.totalDevicesMapped = self.totalDevicesMapped + 1 if self.totalDevicesMapped != 2147483647 else -2147483648
        self.logUtil.putF(unicode(StringMaker().append("Added DeviceId: ").appendint(deviceId).append(" at: ").appendint(index).append(" Total: ").appendint(self.totalDevicesMapped)), self, "getPlayerForDevice")
        return index
    

    def getTotalDevicesInPlay(self):
        total = 0
        for index in range((_jw if [_jw for _jw in (self.totalDevicesMapped - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            if self.playersInPlay[index] == True:
                total = total + 1 if total != 2147483647 else -2147483648
        return total
    

    @java_hints(playerInputId="int")
    def isPlayerInPlay(self, playerInputId):
        return self.playersInPlay[playerInputId]
    

    @java_hints(playerInputId="int")
    def setPlayerInPlay(self, playerInputId):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append("Setting PlayerInPlay with playerInputId: ").appendint(playerInputId)), self, "setPlayerInPlay")
        self.playersInPlay[playerInputId] = True
    

    @java_hints(playerInputId="int")
    def setPlayerOutOfPlay(self, playerInputId):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append("Setting PlayerOutOfPlay with playerInputId: ").appendint(playerInputId)), self, "setPlayerOutOfPlay")
        self.playersInPlay[playerInputId] = False
    

    def getPlayersInPlay(self):
        return self.playersInPlay
# from org.allbinary.game.input.analog.AnalogLocationInputFactory import AnalogLocationInputFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker


def _LocalPlayerInputIdFactory_instance():
    return LocalPlayerInputIdFactory()

lazy_static(LocalPlayerInputIdFactory, "instance", _LocalPlayerInputIdFactory_instance)

