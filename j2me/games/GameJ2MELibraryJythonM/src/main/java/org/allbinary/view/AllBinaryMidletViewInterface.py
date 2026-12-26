# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.view

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.configuration.event.GameInitializedListenerInterface import GameInitializedListenerInterface
from ab.org.allbinary.game.midlet.DemoGameMidletEventListener import DemoGameMidletEventListener
from ab.org.allbinary.midlet.MidletCompositeInterface import MidletCompositeInterface
from ab.org.allbinary.view.EmulatorViewInterface import EmulatorViewInterface


# Java interface
@java_inherited_overloads
class AllBinaryMidletViewInterface(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(MidletCompositeInterface, EmulatorViewInterface, DemoGameMidletEventListener, GameInitializedListenerInterface))
    

    def onResume(self):
        raise NotImplementedError()
    

    def onPause(self):
        raise NotImplementedError()
    

    def onDestroy(self):
        raise NotImplementedError()


