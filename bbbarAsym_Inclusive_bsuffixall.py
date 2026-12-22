from HiggsAnalysis.CombinedLimit.PhysicsModel import *
import ROOT, os


class bbbarAsym(PhysicsModel):
    "assume the SM coupling but let the Higgs mass to float"
    def __init__(self):
        PhysicsModel.__init__(self)



    def doParametersOfInterest(self):
        print("<doParametersOfInterest>")
        """Create POI out of signal strength """
        #####---POIs -> slope/intercept  -> slopeshape's signal strength & nominal shape's signal strength.

        POI_LIST=[]
        self.modelBuilder.doVar("bPDFasym[0,-1,1]")

        self.modelBuilder.doVar("C[1,0.1,2]")


        POI_LIST.append('bPDFasym')



        self.modelBuilder.factory_( 'expr::r_bbar(\"@0*(1+@1)\", C,bPDFasym)')
        self.modelBuilder.factory_( 'expr::r_b(\"@0*(1-@1)\", C,bPDFasym)')

        self.modelBuilder.factory_( 'expr::r_bbbar(\"@0*@1\", r_bbar,r_b)')
        self.modelBuilder.factory_( 'expr::r_bb(\"@0*@0\", r_b)')
        self.modelBuilder.factory_( 'expr::r_bbbarbbar(\"@0*@0\", r_bbar)')        


        

        POIS=",".join(POI_LIST)
        print(POIS)
        self.modelBuilder.doSet("POI",POIS)


    def setPhysicsOptions(self,physOptions):
        print("<setPhysicsOptions>")
        print(str(physOptions))

        self.opt1=False
        for po in physOptions:
            if po=="someoption":
                self.opt1=True
        
    def getYieldScale(self,bin,process): ##bin process in datacard
        scale=1
        #if 'DYbminus' in process:            
        #    print("DY b-")
        #    scale='r_b'
            
        #elif 'DYbplus' in process:
        #    print("DY b+")
        #    scale='r_bbar'
        ##---bb
        if process.endswith('_bb'):
            scale='r_bb'
        elif process.endswith('_bbarbbar'):
            scale='r_bbarbbar'
        elif process.endswith('_bbbar'):
            scale='r_bbbar'
        elif process.endswith('_bbar'):
            scale='r_bbar'
        elif process.endswith('_b'):
            scale='r_b':
            
        print(process,scale)
        return scale
bbbarAsymFit=bbbarAsym()
