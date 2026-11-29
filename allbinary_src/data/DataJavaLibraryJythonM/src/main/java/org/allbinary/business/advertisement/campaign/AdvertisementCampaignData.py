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
# package org.allbinary.business.advertisement.campaign

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AdvertisementCampaignData(object):
    instance = None

    def _init_fields(self):
        self.NAME = "ADVERTISEMENTCAMPAIGN_NAME"
        self.DESCRIPTION = "ADVERTISEMENTCAMPAIGN_DESCRIPTION"
        self.CONFIG = "ADVERTISEMENTCAMPAIGN_CONFIG"
    

    @staticmethod
    def getInstance():
        return AdvertisementCampaignData.instance
    

    def __init__(self):
        AdvertisementCampaignData._init_fields(self)


def _AdvertisementCampaignData_instance():
    return AdvertisementCampaignData()

lazy_static(AdvertisementCampaignData, "instance", _AdvertisementCampaignData_instance)

