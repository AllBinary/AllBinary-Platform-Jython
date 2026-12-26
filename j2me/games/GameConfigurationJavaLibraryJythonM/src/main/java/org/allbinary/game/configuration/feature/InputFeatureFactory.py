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
# package org.allbinary.game.configuration.feature

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InputFeatureFactory(object):
    instance = None

    def _init_fields(self):
        self.REMOVE_DUPLICATE_KEY_PRESSES = InputFeature("Remove Duplicate Key Presses")
        self.INPUT_MAPPING = InputFeature("Input Mapping")
        self.MULTI_KEY_PRESS = InputFeature("Multi Key Press")
        self.SINGLE_KEY_REPEAT_PRESS = InputFeature("Single Key Repeat Press")
        self.SINGLE_KEY_PRESS = InputFeature("Single Key Press")
    

    @staticmethod
    def getInstance():
        return InputFeatureFactory.instance
    

    def __init__(self):
        InputFeatureFactory._init_fields(self)
    

    def isSingleKeyProcessing(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        features = Features.getInstance()
        if features.isFeature(self.SINGLE_KEY_REPEAT_PRESS) or features.isFeature(self.SINGLE_KEY_PRESS):
            return True
        else:
            return False
from ab.org.allbinary.game.configuration.feature.InputFeature import InputFeature


def _InputFeatureFactory_instance():
    return InputFeatureFactory()

lazy_static(InputFeatureFactory, "instance", _InputFeatureFactory_instance)

