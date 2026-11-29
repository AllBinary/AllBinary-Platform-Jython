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
# package org.allbinary.media.graphics.geography.map.racetrack

from __future__ import absolute_import, division, print_function, unicode_literals

import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FinalPositionRaceTrackFactory(object):
    FIRST_POSITION = 1
    index = None
    _lock = threading.RLock()
    

    def __init__(self):
        pass
    

    @staticmethod
    def getInstance():
        with FinalPositionRaceTrackFactory._lock:
            return FinalPositionRaceTrackFactory._getInstance_unlocked()

    @staticmethod
    def _getInstance_unlocked():
        return ((setattr(FinalPositionRaceTrackFactory, "index", FinalPositionRaceTrackFactory.index + 1) or FinalPositionRaceTrackFactory.index) - 1)
    

    @staticmethod
    def reset():
        with FinalPositionRaceTrackFactory._lock:
            return FinalPositionRaceTrackFactory._reset_unlocked()

    @staticmethod
    def _reset_unlocked():
        FinalPositionRaceTrackFactory.index = FinalPositionRaceTrackFactory.FIRST_POSITION


def _FinalPositionRaceTrackFactory_index():
    return FinalPositionRaceTrackFactory.FIRST_POSITION

lazy_static(FinalPositionRaceTrackFactory, "index", _FinalPositionRaceTrackFactory_index)

