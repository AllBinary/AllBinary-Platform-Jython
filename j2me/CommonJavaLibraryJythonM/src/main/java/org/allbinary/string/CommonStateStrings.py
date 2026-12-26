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
# package org.allbinary.string

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CommonStateStrings(object):
    instance = None

    def _init_fields(self):
        self.CONTEXT = "Context: "
        self.FINISH = "finish"
        self.CREATE = "onCreate"
        self.START = "onStart"
        self.RESTART = "onRestart"
        self.RESUME = "onResume"
        self.PAUSE = "onPause"
        self.STOP = "onStop"
        self.DESTROY = "onDestroy"
        self.BIND = "onBind"
        self.ON_SAVE_INSTANCE_STATE = "onSaveInstanceState"
        self.ON_START_COMMAND = "onStartCommand"

    def __init__(self):
        CommonStateStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return CommonStateStrings.instance


def _CommonStateStrings_instance():
    return CommonStateStrings()

lazy_static(CommonStateStrings, "instance", _CommonStateStrings_instance)

