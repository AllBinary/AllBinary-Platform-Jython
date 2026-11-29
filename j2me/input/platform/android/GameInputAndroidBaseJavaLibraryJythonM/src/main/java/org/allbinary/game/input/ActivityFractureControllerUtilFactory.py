# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals



class ActivityFractureControllerUtilFactory(object):
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.game.input.AndroidAPI12KeyFactory import AndroidAPI12KeyFactory
        from ab.org.allbinary.game.input.AndroidAPI9KeyFactory import AndroidAPI9KeyFactory
        from ab.org.allbinary.game.input.AndroidAPI1KeyFactory import AndroidAPI1KeyFactory
        from ab.org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory
        SDK_VERSION = AndroidInfoFactory.getInstance().getVersion()
        if SDK_VERSION <= 8:
            return AndroidAPI1KeyFactory.getInstance()
        elif SDK_VERSION <= 11:
            return AndroidAPI9KeyFactory.getInstance()
        else:
            return AndroidAPI12KeyFactory.getAPI12Instance()
# from org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory


