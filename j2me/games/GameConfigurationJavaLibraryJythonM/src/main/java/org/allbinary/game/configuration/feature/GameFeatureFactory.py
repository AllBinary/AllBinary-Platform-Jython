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


class GameFeatureFactory(object):
    instance = None

    def _init_fields(self):
        self.SOUND = GameFeature("Sound")
        self.MUSIC = GameFeature("Music")
        self.SCREEN_SHAKE = Feature("Screen Shake")
        self.POST_IMAGE_LOADING_MODIFICATION = Feature("Post Image Loading Modification (Scaling, Rotation, or Other)")
        self.HEALTH_BARS = GameFeature("Health Bars")
        self.DAMAGE_FLOATERS = GameFeature("Damage Floaters")
        self.GAME_INPUT_LAYER_PROCESSOR = GameFeature("Game Input Layer Processor")
        self.ARTIFICIAL_INTELLEGENCE_PROCESSOR = GameFeature("Artificial Intelligence Layer Processor")
        self.COLLIDABLE_INTERFACE_LAYER_PROCESSOR = GameFeature("Collidable Interface Layer Processor")
        self.TICKABLE_LAYER_PROCESSOR = GameFeature("Tickable Layer Processor")
        self.CHEATING = GameFeature("Cheating")
        self.DROPPED_ITEMS = GameFeature("Drops")
        self.DROPPED_ITEMS_FROM_DEATH = GameFeature("Drops from Dead")
        self.TEST_DESTROYED_LAYER_PROCESSOR = GameFeature("Destroyed Layer Processor")
        self.COLLISIONS_WITH_SOURCE = GameFeature("Allow Collisions With Source")
        self.COLLISIONS_FORCED_TWO_DIMENSIONAL = GameFeature("Collisions Forced Two Dimensional")
    

    @staticmethod
    def getInstance():
        return GameFeatureFactory.instance
    

    def __init__(self):
        GameFeatureFactory._init_fields(self)
from ab.org.allbinary.game.configuration.feature.GameFeature import GameFeature
from ab.org.allbinary.game.configuration.feature.Feature import Feature


def _GameFeatureFactory_instance():
    return GameFeatureFactory()

lazy_static(GameFeatureFactory, "instance", _GameFeatureFactory_instance)

