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
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class AnimationEventHandler(BasicEventHandler):
    CLASS_LOCK_OBJECT = None
    eventHandler = None
    _lock = threading.RLock()
    

    def __init__(self):
        super(AnimationEventHandler, self).__init__()
    

    @staticmethod
    def getInstance():
        with java_monitor(AnimationEventHandler.CLASS_LOCK_OBJECT):
            return AnimationEventHandler.eventHandler
# from org.allbinary.thread.SynchObject import SynchObject


def _AnimationEventHandler_CLASS_LOCK_OBJECT():
    from ab.org.allbinary.thread.SynchObject import SynchObject
    return SynchObject()

lazy_static(AnimationEventHandler, "CLASS_LOCK_OBJECT", _AnimationEventHandler_CLASS_LOCK_OBJECT)

def _AnimationEventHandler_eventHandler():
    return AnimationEventHandler()

lazy_static(AnimationEventHandler, "eventHandler", _AnimationEventHandler_eventHandler)

