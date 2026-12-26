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
# package org.allbinary.input.automation

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
# from javax.help.event.HelpSetListener import HelpSetListener
from ab.bundle.input.automation.module.configuration.InputAutomationConfigurationModuleChangeListener import InputAutomationConfigurationModuleChangeListener
from ab.bundle.input.automation.robot.InputAutomationRobotChangeListener import InputAutomationRobotChangeListener
# from javax.swing.JFrame import JFrame


@java_inherited_overloads
class InputAutomationJFrame(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(JFrame, InputAutomationConfigurationModuleChangeListener, InputAutomationRobotChangeListener, HelpSetListener))
    INPUTAUTOMATION_JFRAME = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("inputAutomationModuleConfigurations", None)
        vars(self).setdefault("inputAutomationModuleFactory", None)
        vars(self).setdefault("inputAutomationModuleInterface", None)
        vars(self).setdefault("runnableInterface", None)
        vars(self).setdefault("thread", None)
        vars(self).setdefault("helpSet", None)
        vars(self).setdefault("uri", None)
        vars(self).setdefault("aboutJMenuItem", None)
        vars(self).setdefault("automationModuleConfigurationJPanel", None)
        vars(self).setdefault("gameRobotJTabbedPane", None)
        vars(self).setdefault("helpJMenuItem", None)
        vars(self).setdefault("inputAutomationModuleJList", None)
        vars(self).setdefault("inputAutomationModuleJPanel", None)
        vars(self).setdefault("jScrollPane1", None)
        vars(self).setdefault("mainJMenuBar", None)
        vars(self).setdefault("modulesJMenuItem", None)
        vars(self).setdefault("noModuleSelectedJDialog", None)
        vars(self).setdefault("noModuleSelectedJLabel", None)
        vars(self).setdefault("optionsJMenu", None)
        vars(self).setdefault("processingJMenu", None)
        vars(self).setdefault("startJMenuItem", None)
        vars(self).setdefault("stopJMenuItem", None)
        vars(self).setdefault("stopOnFocusJCheckBoxMenuItem", None)
        vars(self).setdefault("subscriptionJMenuItem", None)
        vars(self).setdefault("toolsJMenu", None)
        vars(self).setdefault("updatesJMenuItem", None)

    def _init_fields(self):
        from ab.org.allbinary.input.automation.module.configuration.InputAutomationModuleConfigurations import InputAutomationModuleConfigurations
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.inputAutomationModuleConfigurations = InputAutomationModuleConfigurations()
        if "inputAutomationModuleFactory" not in vars(self): self.inputAutomationModuleFactory = None
        if "inputAutomationModuleInterface" not in vars(self): self.inputAutomationModuleInterface = None
        if "runnableInterface" not in vars(self): self.runnableInterface = None
        if "thread" not in vars(self): self.thread = None
        if "helpSet" not in vars(self): self.helpSet = None
        self.uri = URI("http://geocities.com/allbinary/")
        if "aboutJMenuItem" not in vars(self): self.aboutJMenuItem = None
        if "automationModuleConfigurationJPanel" not in vars(self): self.automationModuleConfigurationJPanel = None
        if "gameRobotJTabbedPane" not in vars(self): self.gameRobotJTabbedPane = None
        if "helpJMenuItem" not in vars(self): self.helpJMenuItem = None
        if "inputAutomationModuleJList" not in vars(self): self.inputAutomationModuleJList = None
        if "inputAutomationModuleJPanel" not in vars(self): self.inputAutomationModuleJPanel = None
        if "jScrollPane1" not in vars(self): self.jScrollPane1 = None
        if "mainJMenuBar" not in vars(self): self.mainJMenuBar = None
        if "modulesJMenuItem" not in vars(self): self.modulesJMenuItem = None
        if "noModuleSelectedJDialog" not in vars(self): self.noModuleSelectedJDialog = None
        if "noModuleSelectedJLabel" not in vars(self): self.noModuleSelectedJLabel = None
        if "optionsJMenu" not in vars(self): self.optionsJMenu = None
        if "processingJMenu" not in vars(self): self.processingJMenu = None
        if "startJMenuItem" not in vars(self): self.startJMenuItem = None
        if "stopJMenuItem" not in vars(self): self.stopJMenuItem = None
        if "stopOnFocusJCheckBoxMenuItem" not in vars(self): self.stopOnFocusJCheckBoxMenuItem = None
        if "subscriptionJMenuItem" not in vars(self): self.subscriptionJMenuItem = None
        if "toolsJMenu" not in vars(self): self.toolsJMenu = None
        if "updatesJMenuItem" not in vars(self): self.updatesJMenuItem = None
    

    def __init__(self):
        InputAutomationJFrame._java_defaults(self)
        from ab.java.net.URL import URL
        from ab.org.allbinary.logic.java.help.JavaHelpUtil import JavaHelpUtil
        super(InputAutomationJFrame, self).__init__()
        InputAutomationJFrame._init_fields(self)
        self.initComponents()
        url = __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.classResource(type(self), "/help/Help.hs", False)
        self.logUtil.putF("URL: " + java_str(url), self, self.commonStrings.CONSTRUCTOR)
        self.helpSet = JavaHelpUtil.getInstance().getHelpSet(url)
        url = __import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.classResource(type(self), "/resources/allbinaryicon8bit.jpg", False)
        imageIcon = ImageIcon(url)
        self.setIconImage(imageIcon.getImage())
        self.init()
    

    @java_hints(helpSetEvent="HelpSetEvent")
    def helpSetAdded(self, helpSetEvent):
        self.helpSet.add(helpSetEvent.getHelpSet())
    

    @java_hints(helpSetEvent="HelpSetEvent")
    def helpSetRemoved(self, helpSetEvent):
        self.helpSet.remove(helpSetEvent.getHelpSet())
    

    # throws Exception
    def init(self):
        from ab.java.util.List import List
        from ab.org.allbinary.gui.swing.workers.JListSwingWorker import JListSwingWorker
        from ab.org.allbinary.input.automation.configuration.InputAutomationConfigurationFactory import InputAutomationConfigurationFactory
        from ab.org.allbinary.input.automation.module.InputAutomationModuleFactoryFactory import InputAutomationModuleFactoryFactory
        from ab.org.allbinary.input.automation.module.configuration.InputAutomationModuleConfiguration import InputAutomationModuleConfiguration
        from ab.org.allbinary.input.automation.module.configuration.InputAutomationModuleConfigurations import InputAutomationModuleConfigurations
        from ab.org.allbinary.logic.system.security.licensing.InputAutomationClientInformationFactory import InputAutomationClientInformationFactory
        inputAutomationConfigurationFactory = InputAutomationConfigurationFactory.getInstance()
        inputAutomationConfigurationFactory.init(InputAutomationClientInformationFactory.getInstance())
        inputAutomationModuleConfigurationList = inputAutomationConfigurationFactory.inputAutomationConfiguration.getInputAutomationModuleConfigurationList()
        if inputAutomationModuleConfigurationList is None:
            pass
        else:
            self.inputAutomationModuleConfigurations = InputAutomationModuleConfigurations(inputAutomationModuleConfigurationList)
        self.inputAutomationModuleFactory = InputAutomationModuleFactoryFactory(self.inputAutomationModuleConfigurations, self)
        (JListSwingWorker(self.inputAutomationModuleJList, self.inputAutomationModuleFactory.getListModel())).execute()
        self.gameRobotJTabbedPane.setEnabledAt(1, False)
        self.gameRobotJTabbedPane.setSelectedIndex(0)
    

    def initComponents(self):
        self.noModuleSelectedJDialog = JDialog()
        self.noModuleSelectedJLabel = JLabel()
        self.gameRobotJTabbedPane = JTabbedPane()
        self.inputAutomationModuleJPanel = JPanel()
        self.jScrollPane1 = JScrollPane()
        self.inputAutomationModuleJList = JList()
        self.automationModuleConfigurationJPanel = JPanel()
        self.mainJMenuBar = JMenuBar()
        self.processingJMenu = JMenu()
        self.startJMenuItem = JMenuItem()
        self.stopJMenuItem = JMenuItem()
        self.optionsJMenu = JMenu()
        self.stopOnFocusJCheckBoxMenuItem = JCheckBoxMenuItem()
        self.toolsJMenu = JMenu()
        self.helpJMenuItem = JMenuItem()
        self.updatesJMenuItem = JMenuItem()
        self.subscriptionJMenuItem = JMenuItem()
        self.modulesJMenuItem = JMenuItem()
        self.aboutJMenuItem = JMenuItem()
        self.noModuleSelectedJDialog.setMinimumSize(Dimension(200, 100))
        self.noModuleSelectedJLabel.setText("Please Select A Module")
        noModuleSelectedJDialogLayout = GroupLayout(self.noModuleSelectedJDialog.getContentPane())
        self.noModuleSelectedJDialog.getContentPane().setLayout(noModuleSelectedJDialogLayout)
        noModuleSelectedJDialogLayout.setHorizontalGroup(noModuleSelectedJDialogLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(noModuleSelectedJDialogLayout.createSequentialGroup().addContainerGap().addComponent(self.noModuleSelectedJLabel).addContainerGap(GroupLayout.DEFAULT_SIZE, 32767)))
        noModuleSelectedJDialogLayout.setVerticalGroup(noModuleSelectedJDialogLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addComponent(self.noModuleSelectedJLabel, GroupLayout.Alignment.TRAILING, GroupLayout.DEFAULT_SIZE, 48, 32767))
        self.setDefaultCloseOperation(WindowConstants.EXIT_ON_CLOSE)
        self.setMinimumSize(Dimension(325, 215))
        self.setResizable(False)
        _java_listener_owner = self
        class _JavaListenerN69680(WindowFocusListener):
            
            

            @java_hints(evt="WindowEvent")
            def windowGainedFocus(self, evt):
                (self if hasattr(self, "formWindowGainedFocus") else _java_listener_owner).formWindowGainedFocus(evt)
            

            @java_hints(evt="WindowEvent")
            def windowLostFocus(self, evt):
                (self if hasattr(self, "formWindowLostFocus") else _java_listener_owner).formWindowLostFocus(evt)
        self.addWindowFocusListener(_JavaListenerN69680()
            )
        _java_listener_owner = self
        class _JavaListenerN69846(FocusAdapter):
            
            

            @java_hints(evt="FocusEvent")
            def focusGained(self, evt):
                (self if hasattr(self, "formFocusGained") else _java_listener_owner).formFocusGained(evt)
            

            @java_hints(evt="FocusEvent")
            def focusLost(self, evt):
                (self if hasattr(self, "formFocusLost") else _java_listener_owner).formFocusLost(evt)
        self.addFocusListener(_JavaListenerN69846()
            )
        self.gameRobotJTabbedPane.setMinimumSize(Dimension(320, 200))
        self.inputAutomationModuleJList.setMinimumSize(Dimension(200, 0))
        _java_listener_owner = self
        class _JavaListenerN70121(ListSelectionListener):
            
            

            @java_hints(evt="ListSelectionEvent")
            def valueChanged(self, evt):
                (self if hasattr(self, "inputAutomationModuleJListValueChanged") else _java_listener_owner).inputAutomationModuleJListValueChanged(evt)
        self.inputAutomationModuleJList.addListSelectionListener(_JavaListenerN70121()
            )
        self.jScrollPane1.setViewportView(self.inputAutomationModuleJList)
        inputAutomationModuleJPanelLayout = GroupLayout(self.inputAutomationModuleJPanel)
        self.inputAutomationModuleJPanel.setLayout(inputAutomationModuleJPanelLayout)
        inputAutomationModuleJPanelLayout.setHorizontalGroup(inputAutomationModuleJPanelLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(inputAutomationModuleJPanelLayout.createSequentialGroup().addComponent(self.jScrollPane1, GroupLayout.PREFERRED_SIZE, 199, GroupLayout.PREFERRED_SIZE).addContainerGap(367, 32767)))
        inputAutomationModuleJPanelLayout.setVerticalGroup(inputAutomationModuleJPanelLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(inputAutomationModuleJPanelLayout.createSequentialGroup().addComponent(self.jScrollPane1, GroupLayout.PREFERRED_SIZE, 330, GroupLayout.PREFERRED_SIZE).addContainerGap(GroupLayout.DEFAULT_SIZE, 32767)))
        self.gameRobotJTabbedPane.addTab("Modules", self.inputAutomationModuleJPanel)
        automationModuleConfigurationJPanelLayout = GroupLayout(self.automationModuleConfigurationJPanel)
        self.automationModuleConfigurationJPanel.setLayout(automationModuleConfigurationJPanelLayout)
        automationModuleConfigurationJPanelLayout.setHorizontalGroup(automationModuleConfigurationJPanelLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addGap(0, 566, 32767))
        automationModuleConfigurationJPanelLayout.setVerticalGroup(automationModuleConfigurationJPanelLayout.createParallelGroup(GroupLayout.Alignment.LEADING).addGap(0, 334, 32767))
        self.gameRobotJTabbedPane.addTab("Configuration", self.automationModuleConfigurationJPanel)
        self.processingJMenu.setText("Processing")
        self.processingJMenu.setToolTipText("Set module processing state")
        self.startJMenuItem.setText(self.commonStrings.START)
        _java_listener_owner = self
        class _JavaListenerN71194(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "startJMenuItemActionPerformed") else _java_listener_owner).startJMenuItemActionPerformed(evt)
        self.startJMenuItem.addActionListener(_JavaListenerN71194()
            )
        self.processingJMenu.add(self.startJMenuItem)
        self.stopJMenuItem.setText("Stop")
        _java_listener_owner = self
        class _JavaListenerN71370(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "stopJMenuItemActionPerformed") else _java_listener_owner).stopJMenuItemActionPerformed(evt)
        self.stopJMenuItem.addActionListener(_JavaListenerN71370()
            )
        self.processingJMenu.add(self.stopJMenuItem)
        self.mainJMenuBar.add(self.processingJMenu)
        self.optionsJMenu.setText("Options")
        _java_listener_owner = self
        class _JavaListenerN71583(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "optionsJMenuActionPerformed") else _java_listener_owner).optionsJMenuActionPerformed(evt)
        self.optionsJMenu.addActionListener(_JavaListenerN71583()
            )
        self.stopOnFocusJCheckBoxMenuItem.setSelected(True)
        self.stopOnFocusJCheckBoxMenuItem.setEnabled(False)
        self.stopOnFocusJCheckBoxMenuItem.setLabel("Stop Module On Focus")
        _java_listener_owner = self
        class _JavaListenerN71782(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "stopOnFocusJCheckBoxMenuItemActionPerformed") else _java_listener_owner).stopOnFocusJCheckBoxMenuItemActionPerformed(evt)
        self.stopOnFocusJCheckBoxMenuItem.addActionListener(_JavaListenerN71782()
            )
        self.optionsJMenu.add(self.stopOnFocusJCheckBoxMenuItem)
        self.mainJMenuBar.add(self.optionsJMenu)
        self.toolsJMenu.setText("Help")
        self.helpJMenuItem.setText("Help")
        _java_listener_owner = self
        class _JavaListenerN72025(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "helpJMenuItemActionPerformed") else _java_listener_owner).helpJMenuItemActionPerformed(evt)
        self.helpJMenuItem.addActionListener(_JavaListenerN72025()
            )
        self.toolsJMenu.add(self.helpJMenuItem)
        self.updatesJMenuItem.setText("Updates")
        _java_listener_owner = self
        class _JavaListenerN72201(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "updatesJMenuItemActionPerformed") else _java_listener_owner).updatesJMenuItemActionPerformed(evt)
        self.updatesJMenuItem.addActionListener(_JavaListenerN72201()
            )
        self.toolsJMenu.add(self.updatesJMenuItem)
        self.subscriptionJMenuItem.setText("Subscription")
        _java_listener_owner = self
        class _JavaListenerN72377(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "subscriptionJMenuItemActionPerformed") else _java_listener_owner).subscriptionJMenuItemActionPerformed(evt)
        self.subscriptionJMenuItem.addActionListener(_JavaListenerN72377()
            )
        self.toolsJMenu.add(self.subscriptionJMenuItem)
        self.modulesJMenuItem.setText("Module Manager")
        _java_listener_owner = self
        class _JavaListenerN72553(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "modulesJMenuItemActionPerformed") else _java_listener_owner).modulesJMenuItemActionPerformed(evt)
        self.modulesJMenuItem.addActionListener(_JavaListenerN72553()
            )
        self.toolsJMenu.add(self.modulesJMenuItem)
        self.aboutJMenuItem.setText("About")
        _java_listener_owner = self
        class _JavaListenerN72729(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "aboutJMenuItemActionPerformed") else _java_listener_owner).aboutJMenuItemActionPerformed(evt)
        self.aboutJMenuItem.addActionListener(_JavaListenerN72729()
            )
        self.toolsJMenu.add(self.aboutJMenuItem)
        self.mainJMenuBar.add(self.toolsJMenu)
        self.setJMenuBar(self.mainJMenuBar)
        layout = GroupLayout(self.getContentPane())
        self.getContentPane().setLayout(layout)
        layout.setHorizontalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addComponent(self.gameRobotJTabbedPane, GroupLayout.Alignment.TRAILING, GroupLayout.DEFAULT_SIZE, 571, 32767))
        layout.setVerticalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addComponent(self.gameRobotJTabbedPane, GroupLayout.Alignment.TRAILING, GroupLayout.DEFAULT_SIZE, 359, 32767))
        self.pack()
    

    @java_hints(evt="ActionEvent")
    def subscriptionJMenuItemActionPerformed(self, evt):
        try:
            Desktop.getDesktop().browse(self.uri)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "subscriptionJMenuItemActionPerformed", e)
    

    @java_hints(evt="ActionEvent")
    def updatesJMenuItemActionPerformed(self, evt):
        try:
            Desktop.getDesktop().browse(self.uri)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "updatesJMenuItemActionPerformed", e)
    

    @java_hints(evt="ActionEvent")
    def aboutJMenuItemActionPerformed(self, evt):
        from ab.org.allbinary.gui.dialog.BasicTextJDialog import BasicTextJDialog
        textJDialog = BasicTextJDialog("Copyright (c) 2002-2007 AllBinary")
        textJDialog.setVisible(True)
        textJDialog.setLocationRelativeTo(self)
    

    @java_hints(evt="ActionEvent")
    def modulesJMenuItemActionPerformed(self, evt):
        from ab.org.allbinary.input.automation.osgi.DesktopBundle import DesktopBundle
        try:
            DesktopBundle().start()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "modulesJMenuItemActionPerformed", e)
    

    @java_hints(evt="ActionEvent")
    def helpJMenuItemActionPerformed(self, evt):
        from ab.org.allbinary.logic.java.help.JavaHelpUtil import JavaHelpUtil
        JavaHelpUtil.getInstance().show(self.helpSet)
    

    @java_hints(evt="ActionEvent")
    def stopOnFocusJCheckBoxMenuItemActionPerformed(self, evt):
        pass
    

    @java_hints(evt="ActionEvent")
    def optionsJMenuActionPerformed(self, evt):
        pass
    

    @java_hints(evt="WindowEvent")
    def formWindowLostFocus(self, evt):
        self.logUtil.putF("Nothing", self, "focusLost")
    

    @java_hints(evt="WindowEvent")
    def formWindowGainedFocus(self, evt):
        if java_predicate(self.stopOnFocusJCheckBoxMenuItem, "isSelected"):
            self.logUtil.putF("Stopping", self, "focusGained")
            if self.runnableInterface is not None:
                self.runnableInterface.setRunning(False)
    

    @java_hints(evt="FocusEvent")
    def formFocusLost(self, evt):
        pass
    

    @java_hints(evt="FocusEvent")
    def formFocusGained(self, evt):
        pass
    

    @java_hints(evt="ListSelectionEvent")
    def inputAutomationModuleJListValueChanged(self, evt):
        try:
            gameAutomationRobotModuleNameString = self.inputAutomationModuleJList.getSelectedValue()
            if gameAutomationRobotModuleNameString is not None:
                self.inputAutomationModuleInterface = self.inputAutomationModuleFactory.getInstance(gameAutomationRobotModuleNameString)
                self.getAutomationModuleConfigurationJPanel().removeAll()
                layout = self.getAutomationModuleConfigurationJPanel().getLayout()
                layout.setHorizontalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGap(0, 395, 32767).addComponent(self.inputAutomationModuleInterface.getConfigurationJPanel(), GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE))
                layout.setVerticalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGap(0, 256, 32767).addComponent(self.inputAutomationModuleInterface.getConfigurationJPanel(), GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE))
                self.gameRobotJTabbedPane.setEnabledAt(1, True)
                self.logUtil.putF("Setting Module: " + (gameAutomationRobotModuleNameString if gameAutomationRobotModuleNameString is not None else "null") + " and Configuration JPanel", self, "gameAutomationRobotModuleJListValueChanged")
            else:
                self.logUtil.putF("Module name was null", self, "gameAutomationRobotModuleJListValueChanged")
                self.gameRobotJTabbedPane.setEnabledAt(1, False)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "gameAutomationRobotModuleJListValueChanged", e)
    

    @java_hints(evt="ActionEvent")
    def stopJMenuItemActionPerformed(self, evt):
        if self.runnableInterface is not None:
            self.runnableInterface.setRunning(False)
        else:
            self.noModuleSelectedJDialog.setVisible(True)
            self.noModuleSelectedJDialog.setLocationRelativeTo(self)
    

    @java_hints(evt="ActionEvent")
    def startJMenuItemActionPerformed(self, evt):
        try:
            self.logUtil.putF("Starting", self, "startJMenuItemActionPerformed")
            if self.inputAutomationModuleInterface is not None:
                self.runnableInterface = self.inputAutomationModuleInterface.getInstance()
                if self.runnableInterface is not None:
                    self.thread = JavaThread(target=self.runnableInterface.run)
                    self.thread.setPriority(1 + 1)
                    self.thread.start()
                else:
                    self.logUtil.putF("Runnnable was null", self, "startJMenuItemActionPerformed")
                    self.noModuleSelectedJDialog.setVisible(True)
                    self.noModuleSelectedJDialog.setLocationRelativeTo(self)
            else:
                self.logUtil.putF("InputAutomationModuleInterface was null", self, "startJMenuItemActionPerformed")
                self.noModuleSelectedJDialog.setVisible(True)
                self.noModuleSelectedJDialog.setLocationRelativeTo(self)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "startJMenuItemActionPerformed", e)
    

    @staticmethod
    def getInstance():
        return InputAutomationJFrame.INPUTAUTOMATION_JFRAME
    

    @staticmethod
    def destroy():
        InputAutomationJFrame.INPUTAUTOMATION_JFRAME.setVisible(False)
    

    @staticmethod
    @java_hints(inputAutomationBundleActivatorListenerInterface="InputAutomationBundleActivatorListenerInterface")
    def create(inputAutomationBundleActivatorListenerInterface):
        from ab.org.allbinary.thread.ARunnable import ARunnable
        from ab.bundle.input.automation.InputAutomationBundleActivatorListenerInterface import InputAutomationBundleActivatorListenerInterface
        from ab.org.allbinary.globals.AppUrlGlobals import AppUrlGlobals
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.input.automation.robot.InputRobotFactory import InputRobotFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.system.loader.WebappClassLoaderInfo import WebappClassLoaderInfo
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        LogConfigTypeFactory.getInstance()
        appUrlGlobals = AppUrlGlobals()
        appUrlGlobals.setWebappPath("G:/mnt/bc/mydev/work_automation/automation/run/")
        URLGLOBALS.init(appUrlGlobals)
        WebappClassLoaderInfo.setLoader(__import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.getSystemClassLoader())
        class _JavaListenerN76836(ARunnable):
            
            

            def run(self):
                from ab.org.allbinary.input.automation.robot.InputRobotFactory import InputRobotFactory
                from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
                from ab.org.allbinary.string.CommonStrings import CommonStrings
                logUtil = LogUtil.getInstance()
                commonStrings = CommonStrings.getInstance()
                try:
                    logUtil.putF("Running", self, commonStrings.RUN)
                    InputAutomationJFrame.INPUTAUTOMATION_JFRAME = InputAutomationJFrame()
                    InputRobotFactory.getInstance().addListener(InputAutomationJFrame.getInstance())
                    if inputAutomationBundleActivatorListenerInterface is not None:
                        inputAutomationBundleActivatorListenerInterface.registerAsService()
                        inputAutomationBundleActivatorListenerInterface.useServices()
                    InputAutomationJFrame.INPUTAUTOMATION_JFRAME.setVisible(True)
                except Exception as e:
                    logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
        EventQueue.invokeLater(_JavaListenerN76836()
            )
    

    # throws Exception
    @staticmethod
    @java_hints(args="list[str]")
    def main(args):
        InputAutomationJFrame.create(None)
    

    def getAutomationModuleConfigurationJPanel(self):
        return self.automationModuleConfigurationJPanel
    

    @java_hints(automationModuleConfigurationJPanel="JPanel")
    def setAutomationModuleConfigurationJPanel(self, automationModuleConfigurationJPanel):
        self.automationModuleConfigurationJPanel = automationModuleConfigurationJPanel
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(inputAutomationRobotChangeEvent="InputAutomationRobotChangeEvent")
    def onAdd_j1_1(self, inputAutomationRobotChangeEvent):
        from ab.org.allbinary.input.automation.robot.InputRobotFactory import InputRobotFactory
        from ab.org.allbinary.input.automation.robot.osgi.InputAutomationRobotChangeEvent import InputAutomationRobotChangeEvent
        try:
            self.logUtil.putF(self.commonStrings.START, self, "onAdd")
            InputRobotFactory.getInstance().add(inputAutomationRobotChangeEvent.getInputAutomationRobotInterfaceWrapper().getInputRobotInterface())
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "onAdd", e)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(inputAutomationRobotChangeEvent="InputAutomationRobotChangeEvent")
    def onRemove_j1_1(self, inputAutomationRobotChangeEvent):
        from ab.org.allbinary.input.automation.robot.InputRobotFactory import InputRobotFactory
        from ab.org.allbinary.input.automation.robot.osgi.InputAutomationRobotChangeEvent import InputAutomationRobotChangeEvent
        try:
            self.logUtil.putF(self.commonStrings.START, self, "onRemove")
            InputRobotFactory.getInstance().add(inputAutomationRobotChangeEvent.getInputAutomationRobotInterfaceWrapper().getInputRobotInterface())
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "onRemove", e)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(inputAutomationConfigurationChangeEvent="InputAutomationConfigurationModuleChangeEvent")
    def onAdd_j1_2(self, inputAutomationConfigurationChangeEvent):
        from ab.org.allbinary.input.automation.configuration.InputAutomationConfigurationModuleChangeEvent import InputAutomationConfigurationModuleChangeEvent
        try:
            self.logUtil.putF(self.commonStrings.START, self, "onAdd")
            self.inputAutomationModuleConfigurations.add(inputAutomationConfigurationChangeEvent.getInputAutomationModuleConfiguration())
            self.init()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "onAdd", e)

    def onAdd(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "InputAutomationRobotChangeEvent" for base in type(args[0]).__mro__)):
            return InputAutomationJFrame.__dict__["onAdd_j1_1"].__get__(self, InputAutomationJFrame)(*args)
        if len(args) == 1:
            return InputAutomationJFrame.__dict__["onAdd_j1_2"].__get__(self, InputAutomationJFrame)(*args)
        implementation = InputAutomationJFrame.__dict__.get("onAdd_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, InputAutomationJFrame)(*args)
        return super(InputAutomationJFrame, self).onAdd(*args)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(inputAutomationConfigurationChangeEvent="InputAutomationConfigurationModuleChangeEvent")
    def onRemove_j1_2(self, inputAutomationConfigurationChangeEvent):
        from ab.java.util.List import List
        from ab.org.allbinary.input.automation.configuration.InputAutomationConfiguration import InputAutomationConfiguration
        from ab.org.allbinary.input.automation.configuration.InputAutomationConfigurationFactory import InputAutomationConfigurationFactory
        from ab.org.allbinary.input.automation.configuration.InputAutomationConfigurationModuleChangeEvent import InputAutomationConfigurationModuleChangeEvent
        from ab.org.allbinary.input.automation.module.configuration.InputAutomationModuleConfiguration import InputAutomationModuleConfiguration
        from ab.org.allbinary.input.automation.module.configuration.InputAutomationModuleConfigurations import InputAutomationModuleConfigurations
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            self.logUtil.putF(self.commonStrings.START, self, "onRemove")
            inputAutomationConfiguration = InputAutomationConfigurationFactory.getInstance().inputAutomationConfiguration
            inputAutomationModuleConfigurationList = inputAutomationConfiguration.getInputAutomationModuleConfigurationList()
            if inputAutomationModuleConfigurationList is None:
                logUtil = LogUtil.getInstance()
                commonStrings = CommonStrings.getInstance()
                logUtil.putF("inputAutomationModuleConfigurationList: " + java_str(inputAutomationModuleConfigurationList), self, commonStrings.INIT)
                raise Exception()
            inputAutomationModuleConfigurations = InputAutomationModuleConfigurations(inputAutomationConfiguration.getInputAutomationModuleConfigurationList())
            inputAutomationModuleConfigurations.remove(inputAutomationConfigurationChangeEvent.getInputAutomationModuleConfiguration())
            self.init()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "onRemove", e)

    def onRemove(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "InputAutomationRobotChangeEvent" for base in type(args[0]).__mro__)):
            return InputAutomationJFrame.__dict__["onRemove_j1_1"].__get__(self, InputAutomationJFrame)(*args)
        if len(args) == 1:
            return InputAutomationJFrame.__dict__["onRemove_j1_2"].__get__(self, InputAutomationJFrame)(*args)
        implementation = InputAutomationJFrame.__dict__.get("onRemove_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, InputAutomationJFrame)(*args)
        return super(InputAutomationJFrame, self).onRemove(*args)
# from org.allbinary.thread.ARunnable import ARunnable
# from java.net.URI import URI
# from java.net.URL import URL
# from java.awt.Desktop import Desktop
# from java.util.List import List
# from javax.swing.ImageIcon import ImageIcon
# from javax.swing.JDialog import JDialog
# from javax.help.HelpSet import HelpSet
# from javax.help.event.HelpSetEvent import HelpSetEvent
# from bundle.input.automation.InputAutomationBundleActivatorListenerInterface import InputAutomationBundleActivatorListenerInterface
# from org.allbinary.globals.AppUrlGlobals import AppUrlGlobals
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.gui.dialog.BasicTextJDialog import BasicTextJDialog
# from org.allbinary.gui.swing.workers.JListSwingWorker import JListSwingWorker
# from org.allbinary.input.automation.configuration.InputAutomationConfiguration import InputAutomationConfiguration
# from org.allbinary.input.automation.configuration.InputAutomationConfigurationFactory import InputAutomationConfigurationFactory
# from org.allbinary.input.automation.configuration.InputAutomationConfigurationModuleChangeEvent import InputAutomationConfigurationModuleChangeEvent
# from org.allbinary.input.automation.module.InputAutomationModuleFactoryFactory import InputAutomationModuleFactoryFactory
# from org.allbinary.input.automation.module.InputAutomationModuleFactoryInterface import InputAutomationModuleFactoryInterface
# from org.allbinary.input.automation.module.configuration.InputAutomationModuleConfiguration import InputAutomationModuleConfiguration
# from org.allbinary.input.automation.module.configuration.InputAutomationModuleConfigurations import InputAutomationModuleConfigurations
# from org.allbinary.input.automation.osgi.DesktopBundle import DesktopBundle
# from org.allbinary.input.automation.robot.InputRobotFactory import InputRobotFactory
# from org.allbinary.input.automation.robot.osgi.InputAutomationRobotChangeEvent import InputAutomationRobotChangeEvent
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.java.help.JavaHelpUtil import JavaHelpUtil
# from org.allbinary.logic.system.loader.WebappClassLoaderInfo import WebappClassLoaderInfo
# from org.allbinary.logic.system.security.licensing.InputAutomationClientInformationFactory import InputAutomationClientInformationFactory
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.RunnableInterface import RunnableInterface
# from java.awt.Dimension import Dimension
# from java.awt.EventQueue import EventQueue
# from java.awt.event.ActionEvent import ActionEvent
# from java.awt.event.ActionListener import ActionListener
# from java.awt.event.FocusAdapter import FocusAdapter
# from java.awt.event.FocusEvent import FocusEvent
# from java.awt.event.WindowEvent import WindowEvent
# from java.awt.event.WindowFocusListener import WindowFocusListener
# from javax.swing.GroupLayout import GroupLayout
# from javax.swing.JCheckBoxMenuItem import JCheckBoxMenuItem
# from javax.swing.JLabel import JLabel
# from javax.swing.JList import JList
# from javax.swing.JMenu import JMenu
# from javax.swing.JMenuBar import JMenuBar
# from javax.swing.JMenuItem import JMenuItem
# from javax.swing.JPanel import JPanel
# from javax.swing.JScrollPane import JScrollPane
# from javax.swing.JTabbedPane import JTabbedPane
# from javax.swing.WindowConstants import WindowConstants
# from javax.swing.event.ListSelectionEvent import ListSelectionEvent
# from javax.swing.event.ListSelectionListener import ListSelectionListener


