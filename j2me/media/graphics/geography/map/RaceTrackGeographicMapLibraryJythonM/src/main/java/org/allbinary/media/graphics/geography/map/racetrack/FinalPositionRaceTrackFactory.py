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

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FinalPositionRaceTrackFactory(object):
    CLASS_LOCK_OBJECT = None
    FIRST_POSITION = 1
    index = None
    _lock = threading.RLock()
    

    def __init__(self):
        pass
    

    @staticmethod
    def getInstance():
        with java_monitor(FinalPositionRaceTrackFactory.CLASS_LOCK_OBJECT):
            return (setattr(FinalPositionRaceTrackFactory, "index", _jo0 + 1 if [_jo0 for _jo0 in (FinalPositionRaceTrackFactory.index,)][0] < 1073741823 else (_jo0 + 1 if _jo0 != 2147483647 else -2147483648)) or _jo0)
    

    @staticmethod
    def reset():
        with java_monitor(FinalPositionRaceTrackFactory.CLASS_LOCK_OBJECT):
            FinalPositionRaceTrackFactory.index = FinalPositionRaceTrackFactory.FIRST_POSITION
# from org.allbinary.thread.SynchObject import SynchObject


def _FinalPositionRaceTrackFactory_CLASS_LOCK_OBJECT():
    from ab.org.allbinary.thread.SynchObject import SynchObject
    return SynchObject()

lazy_static(FinalPositionRaceTrackFactory, "CLASS_LOCK_OBJECT", _FinalPositionRaceTrackFactory_CLASS_LOCK_OBJECT)

def _FinalPositionRaceTrackFactory_index():
    return FinalPositionRaceTrackFactory.FIRST_POSITION

lazy_static(FinalPositionRaceTrackFactory, "index", _FinalPositionRaceTrackFactory_index)

