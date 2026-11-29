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
# package org.allbinary.game.tracking

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.logic.util.event.AllBinaryEventObjectFactoryInterface import AllBinaryEventObjectFactoryInterface


class TrackingEventFactory(AllBinaryEventObjectFactoryInterface):
    

    def __init__(self):
        pass
    

    def getInstance(self):
        from ab.org.allbinary.game.tracking.TrackingEvent import TrackingEvent
        from ab.org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        return TrackingEvent(TrackingEventHandler.getInstance())
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


