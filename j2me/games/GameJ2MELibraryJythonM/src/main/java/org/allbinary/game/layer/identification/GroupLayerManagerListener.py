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
# package org.allbinary.game.layer.identification

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.layer.event.LayerManagerEventListener import LayerManagerEventListener


@java_inherited_overloads
class GroupLayerManagerListener(LayerManagerEventListener):
    SINGLETON = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("list_", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil = LogUtil.getInstance()
        self.list_ = BasicArrayListD()
    

    @staticmethod
    def getInstance():
        return GroupLayerManagerListener.SINGLETON
    

    def __init__(self):
        GroupLayerManagerListener._java_defaults(self)
        from ab.org.allbinary.layer.event.LayerManagerEventHandler import LayerManagerEventHandler
        super(GroupLayerManagerListener, self).__init__()
        GroupLayerManagerListener._init_fields(self)
        LayerManagerEventHandler.getInstance().addListener(self)
    

    def clear(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        groupList = None
        size = self.list_.size()
        for index in range((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            groupList = self.list_.objectArray[index]
            groupList.clear()
    

    @java_hints(groupInterfaceCompositeInterface="GroupInterfaceCompositeInterface")
    def getGroupSizeFromInterface(self, groupInterfaceCompositeInterface):
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.game.identification.GroupInterfaceCompositeInterface import GroupInterfaceCompositeInterface
        groupInterfaceArray = groupInterfaceCompositeInterface.getGroupInterface()
        return self.getGroupSize(groupInterfaceArray[0])
    

    @java_hints(groupInterface="Group")
    def getGroupSize(self, groupInterface):
        from ab.org.allbinary.game.identification.Group import Group
        id = int(groupInterface.getGroupId())
        return self.getGroupSizeById(id)
    

    @java_hints(groupInterface="Group")
    def getList(self, groupInterface):
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        id = int(groupInterface.getGroupId())
        return self.getListById(id)
    

    @java_hints(groupId="int")
    def getListById(self, groupId):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        groupList = self.list_.objectArray[groupId]
        return groupList
    

    @java_hints(groupId="int")
    def getGroupSizeById(self, groupId):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        groupList = self.list_.objectArray[groupId]
        size = groupList.size()
        return size
    

    @java_hints(groupInterface="Group")
    def areAllOtherGroupsEmpty(self, groupInterface):
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        id = int(groupInterface.getGroupId())
        size = self.list_.size()
        for index in range((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            if id != index:
                groupSize = self.getGroupSizeById(index)
                if groupSize != 0:
                    self.logUtil.putF(unicode(StringMaker().append("Group Size: ").appendint(groupSize)), self, "areAllOtherGroupsEmpty")
                    return False
        return True
    

    @java_hints(id="int", excludeGroupList="BasicArrayList")
    def isIdInList(self, id, excludeGroupList):
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        size = excludeGroupList.size()
        groupInterfaceArray = None
        groupInterface = None
        groupId = 0
        for index in range((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            groupInterfaceArray = excludeGroupList.objectArray[index]
            size2 = len(groupInterfaceArray)
            for index2 in range(0, size2):
                groupInterface = groupInterfaceArray[index2]
                groupId = int(groupInterface.getGroupId())
                if groupId == id:
                    return True
        return False
    

    @java_hints(excludeGroupList="BasicArrayList", maxSize="int")
    def areAllOtherGroupsLessThan(self, excludeGroupList, maxSize):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        size = self.list_.size()
        for index in range((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            if not (self.isIdInList(index, excludeGroupList)):
                groupSize = self.getGroupSizeById(index)
                if groupSize >= maxSize:
                    return False
        return True
    

    @java_hints(total="int")
    def init(self, total):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        while self.list_.size() <= (_jw if [_jw for _jw in (total + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            self.list_.add(BasicArrayListD())
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    # throws Exception
    @java_hints(layerManagerEvent="LayerManagerEvent")
    def onCreateLayerManagerEvent(self, layerManagerEvent):
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.event.LayerManagerEvent import LayerManagerEvent
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        layerInterface = layerManagerEvent.getLayerInterface()
        groupInterfaceArray = layerInterface.getGroupInterface()
        size = len(groupInterfaceArray)
        id = 0
        groupList = None
        for index in range(0, size):
            id = int(groupInterfaceArray[index].getGroupId())
            groupList = self.list_.objectArray[id]
            if groupList is None:
                self.logUtil.putF(unicode(StringMaker().append("id: ").appendint(id)), self, "onCreateLayerManagerEvent")
            if not (groupList.contains(layerInterface)):
                groupList.add(layerInterface)
            else:
                pass
    

    # throws Exception
    @java_hints(layerManagerEvent="LayerManagerEvent")
    def onDeleteLayerManagerEvent(self, layerManagerEvent):
        from ab.org.allbinary.game.identification.Group import Group
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.event.LayerManagerEvent import LayerManagerEvent
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        layerInterface = layerManagerEvent.getLayerInterface()
        groupInterfaceArray = layerInterface.getGroupInterface()
        size = len(groupInterfaceArray)
        id = 0
        groupList = None
        for index in range(0, size):
            id = int(groupInterfaceArray[index].getGroupId())
            groupList = self.list_.objectArray[id]
            groupList.remove(layerInterface)
    

    def log(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringBuffer = StringMaker()
        GROUP = "Group: "
        SPACE = CommonSeps.getInstance().SPACE
        TOTAL_LABEL = CommonLabels.getInstance().TOTAL_LABEL
        size = self.list_.size()
        for index in range((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            groupList = self.list_.objectArray[index]
            stringBuffer.append(GROUP)
            stringBuffer.appendint(index)
            stringBuffer.append(SPACE)
            stringBuffer.append(TOTAL_LABEL)
            stringBuffer.appendint(groupList.size())
            stringBuffer.append(SPACE)
        self.logUtil.putF(unicode(stringBuffer), self, "log")
# from org.allbinary.game.identification.Group import Group
# from org.allbinary.game.identification.GroupInterfaceCompositeInterface import GroupInterfaceCompositeInterface
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.event.LayerManagerEvent import LayerManagerEvent
# from org.allbinary.layer.event.LayerManagerEventHandler import LayerManagerEventHandler
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _GroupLayerManagerListener_SINGLETON():
    return GroupLayerManagerListener()

lazy_static(GroupLayerManagerListener, "SINGLETON", _GroupLayerManagerListener_SINGLETON)

