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
# package org.allbinary.game.terrain

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.logic.util.event.AllBinaryEventObjectFactoryInterface import AllBinaryEventObjectFactoryInterface


class TerrainEventFactory(AllBinaryEventObjectFactoryInterface):
    

    def __init__(self):
        pass
    

    def getInstance(self):
        from ab.org.allbinary.game.terrain.TerrainEvent import TerrainEvent
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        return TerrainEvent(NullUtil.getInstance().NULL_OBJECT)
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


