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
# package org.allbinary.business.user.role

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicUserRoleFactory(object):
    instance = None

    def _init_fields(self):
        self.INACTIVITYTIMEOUT = 360000000
        self.CUSTOMERTIMEOUT = 360000000
        self.CUSTOMERMAXSESSIONTIME = 360000000
        self.MAXSESSIONTIME = 360000000
        self.INSTALLER = BasicUserRole("Installer", 16, self.MAXSESSIONTIME, self.INACTIVITYTIMEOUT)
        self.ADMINISTRATOR = BasicUserRole("Administrator", 0, self.MAXSESSIONTIME, self.INACTIVITYTIMEOUT)
        self.CUSTOMER = BasicUserRole("CustomerUser", "Customer User", 1, self.CUSTOMERTIMEOUT, self.CUSTOMERMAXSESSIONTIME)
        self.SUBSCRIBERCUSTOMER = BasicUserRole("SubscriberUser", "Subscriber User", 2, self.CUSTOMERTIMEOUT, self.CUSTOMERMAXSESSIONTIME)
        self.WHOLESALECUSTOMER = BasicUserRole("WholesaleUser", "Wholesale User", 3, self.CUSTOMERTIMEOUT, self.CUSTOMERMAXSESSIONTIME)
        self.STOREMANAGER = BasicUserRole("StoreManager", "Store Manager", 4, self.MAXSESSIONTIME, self.INACTIVITYTIMEOUT)
        self.PRODUCTMANAGER = BasicUserRole("ProductManager", "Product Manager", 5, self.MAXSESSIONTIME, self.INACTIVITYTIMEOUT)
        self.CUSTOMERMANAGER = BasicUserRole("UserManager", "User Manager", 6, self.MAXSESSIONTIME, self.INACTIVITYTIMEOUT)
        self.PAYMENTMANAGER = BasicUserRole("PaymentManager", "Payment Manager", 7, self.MAXSESSIONTIME, self.INACTIVITYTIMEOUT)
        self.ORDERMANAGER = BasicUserRole("OrderManager", "Order Manager", 8, self.MAXSESSIONTIME, self.INACTIVITYTIMEOUT)
        self.WEBMANAGER = BasicUserRole("WebManager", "Web Manager", 9, self.MAXSESSIONTIME, self.INACTIVITYTIMEOUT)
        self.REVIEWER = BasicUserRole("Reviewer", 10, self.MAXSESSIONTIME, self.INACTIVITYTIMEOUT)
        self.SHIPPING = BasicUserRole("Shipping", 11, self.MAXSESSIONTIME, self.INACTIVITYTIMEOUT)
        self.ADJUSTER = BasicUserRole("Adjuster", 12, self.MAXSESSIONTIME, self.INACTIVITYTIMEOUT)
        self.WORKFLOWEDITOR = BasicUserRole("WorkFlowEditor", "WorkFlow Editor", 13, self.MAXSESSIONTIME, self.INACTIVITYTIMEOUT)
        self.WIZARD = BasicUserRole("WizardUser", "Wizard User", 14, self.MAXSESSIONTIME, self.INACTIVITYTIMEOUT)
        self.VIEWEDITOR = BasicUserRole("ViewEditor", "View Editor", 15, self.MAXSESSIONTIME, self.INACTIVITYTIMEOUT)

    def __init__(self):
        BasicUserRoleFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BasicUserRoleFactory.instance
from ab.org.allbinary.business.user.role.BasicUserRole import BasicUserRole


def _BasicUserRoleFactory_instance():
    return BasicUserRoleFactory()

lazy_static(BasicUserRoleFactory, "instance", _BasicUserRoleFactory_instance)

