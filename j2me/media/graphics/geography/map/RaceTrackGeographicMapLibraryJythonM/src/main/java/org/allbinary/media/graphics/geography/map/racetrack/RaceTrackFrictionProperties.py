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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class RaceTrackFrictionProperties(object):

    def _init_fields(self):
        if "ROAD_FRICTION_NOMINATOR" not in vars(self): self.ROAD_FRICTION_NOMINATOR = 0
        if "GROUND_FRICTION_NOMINATOR" not in vars(self): self.GROUND_FRICTION_NOMINATOR = 0
    

    @java_hints(roadFriction="int", groundFriction="int")
    def __init__(self, roadFriction, groundFriction):
        from ab.org.allbinary.game.physics.friction.FrictionData import FrictionData
        RaceTrackFrictionProperties._init_fields(self)
        self.ROAD_FRICTION_NOMINATOR = FrictionData.getFrictionDenominator() - roadFriction
        self.GROUND_FRICTION_NOMINATOR = FrictionData.getFrictionDenominator() - groundFriction
    

    def getRoadFrictionNominator(self):
        return self.ROAD_FRICTION_NOMINATOR
    

    def getGroundFrictionNominator(self):
        return self.GROUND_FRICTION_NOMINATOR
# from org.allbinary.game.physics.friction.FrictionData import FrictionData


