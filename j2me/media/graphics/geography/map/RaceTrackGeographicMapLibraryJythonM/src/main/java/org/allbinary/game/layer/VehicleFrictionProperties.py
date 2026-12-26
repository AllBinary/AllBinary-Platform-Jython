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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.physics.FrictionProperties import FrictionProperties


@java_inherited_overloads
class VehicleFrictionProperties(FrictionProperties):
    def _java_defaults(self):
        vars(self).setdefault("TIRE_FRICTION_NOMINATOR", 0)
        vars(self).setdefault("BRAKE_FRICTION_NOMINATOR", 0)
        vars(self).setdefault("AIR_FRICTION_NOMINATOR", 0)
        vars(self).setdefault("CRASH_FRICTION_NOMINATOR", 0)

    def _init_fields(self):
        if "TIRE_FRICTION_NOMINATOR" not in vars(self): self.TIRE_FRICTION_NOMINATOR = 0
        if "BRAKE_FRICTION_NOMINATOR" not in vars(self): self.BRAKE_FRICTION_NOMINATOR = 0
        if "AIR_FRICTION_NOMINATOR" not in vars(self): self.AIR_FRICTION_NOMINATOR = 0
        if "CRASH_FRICTION_NOMINATOR" not in vars(self): self.CRASH_FRICTION_NOMINATOR = 0
    

    @java_hints(tireFriction="int", brakeFriction="int", airFriction="int", crashFriction="int")
    def __init__(self, tireFriction, brakeFriction, airFriction, crashFriction):
        VehicleFrictionProperties._java_defaults(self)
        from ab.org.allbinary.game.physics.friction.FrictionData import FrictionData
        super(VehicleFrictionProperties, self).__init__()
        VehicleFrictionProperties._init_fields(self)
        self.TIRE_FRICTION_NOMINATOR = FrictionData.getFrictionDenominator() - tireFriction
        self.BRAKE_FRICTION_NOMINATOR = FrictionData.getFrictionDenominator() - brakeFriction
        self.AIR_FRICTION_NOMINATOR = FrictionData.getFrictionDenominator() - airFriction
        self.CRASH_FRICTION_NOMINATOR = FrictionData.getFrictionDenominator() - crashFriction
    

    def getTireFrictionNominator(self):
        return self.TIRE_FRICTION_NOMINATOR
    

    def getBrakeFrictionNominator(self):
        return self.BRAKE_FRICTION_NOMINATOR
    

    def getAirFrictionNominator(self):
        return self.AIR_FRICTION_NOMINATOR
    

    def getCrashFrictionNominator(self):
        return self.CRASH_FRICTION_NOMINATOR
# from org.allbinary.game.physics.friction.FrictionData import FrictionData


